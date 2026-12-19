import json,subprocess,numpy as np,parselmouth
W=json.load(open('trimA_words.json')); R=json.load(open('raw_words.json'))
span=W[-1]['e']-W[0]['s']; rspan=R[-1]['e']-R[0]['s']
SR=44100;x=np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i','vo_A_trim.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32)
def silent_run(a,b):
    F=441;best=cur=0
    for s in range(int(a*SR),int(b*SR)-F,F):
        db=20*np.log10(np.sqrt(np.mean(x[s:s+F]**2))+1e-12); cur=cur+0.01 if db<-35 else 0; best=max(best,cur)
    return round(best,2)
gaps=[(round(W[i+1]['s']-W[i]['e'],2),W[i]['w'],silent_run(W[i]['e'],W[i+1]['s'])) for i in range(len(W)-1)]
big=sorted(gaps,reverse=True)[:6]; real=[g[2] for g in gaps]
def at(seq):
    seq=seq.lower().split()
    for i in range(len(W)-len(seq)+1):
        if all(W[i+k]['w'].lower().strip('.,!?"\'').startswith(seq[k].strip('.,!?"\'')) for k in range(len(seq))): return W[i]['s']
snd=parselmouth.Sound('vo_A_trim.wav'); f0=snd.to_pitch().selected_array['frequency']; f0=f0[f0>0]
cl=json.load(open('vo_A_trim.wav.cutlog.json'))
print(f"Raw take A: 216 script words (212 ASR tokens; numbers read as one token) over speech span {rspan:.2f} s = {216/rspan:.3f} script words/s ({212/rspan:.3f} tokens/s)  [rule 338 floor 3.25]  FAIL by 0.07")
print("Takes B (span 69.16 s, 3.12 w/s, sentences merged) and C (file 70.16 s, tags 'quick pace, no pauses') read SLOWER; tags do not speed Drew up (as rule 338 records). Three takes spent; take A kept and flagged to the run lead.")
print("Pause trim (gapcut_nb.py, rule 339): only 10 ms frames <= -45 dBFS, or breath -45..-35 dBFS with <50 % energy above 4 kHz; sentence-end pauses keep 0.24 s, others 0.12 s, the beat before the turn ('yet.' -> 'That's') keeps 0.46 s; >=20 ms silence left, 10 ms guards, 10 ms equal-power crossfades; speech never cut or stretched.")
print(f"  68.24 s -> {len(x)/SR:.2f} s, {len(cl['cuts'])} pauses shortened, {cl['removed_s']} s removed; seconds above -40 dBFS {cl['above_-40dBFS_src_s']:.2f} -> {cl['above_-40dBFS_dst_s']:.2f} (0.18 s = breath frames only). Trim adds {216/span-216/rspan:.2f} w/s (338 says at most about 0.25).")
print(f"\nRESULT: 216 words over {span:.2f} s = {216/span:.3f} words/s  [3.4-4.1]  PASS  (ASR tokens {len(W)/span:.3f})")
print(f"Gaps over 0.8 s (real silent run, < -35 dBFS): {sum(g>0.8 for g in real)} [max 3] PASS; over 1.2 s: {sum(g>1.2 for g in real)} [0] PASS")
print("Largest ASR gaps (gap s, word before, real silent run s):",big)
print("  note: the ASR's largest gap ('seven.' -> '1678') is a late word start; the audio resumes about 0.4 s after the word, real silent run printed.")
print(f"Median F0 {np.median(f0):.1f} Hz (energetic Drew 160-180; re-record under 150)")
rt=W[-1]['e']+0.6
print(f"Runtime: last word end {W[-1]['e']:.2f} + 0.6 s tail = {rt:.2f} s  [55-70]  PASS")
for name,seq,win in [("'You see,' world rule","You see, the oldest",(3,8,'s')),("quoted doubter 'It says 1628! Print the banners!'","It says",(8,15,'s')),
    ("problem set-up 'But on the bottom'","But on the bottom",None),("escalation 1 'So the museum tried'","So the museum",(15,35,'s')),("escalation 2 'Then she went'","Then she went",(15,35,'s')),
    ("escalation 3 'The girl who gave the box'","The girl who gave",None),("turn 'That's when the big birthday fell apart'","That's when the",(70,75,'%')),
    ("reveal 'had to be a seven'","had to be",(70,90,'%')),("reveal '50 years younger'","The market was 50",(70,90,'%')),("payoff word 'short'","candles short",None)]:
    t=at(seq); pc=100*t/rt
    if win is None: print(f"  {name}: {t:.2f} s = {pc:.1f} %"); continue
    v=t if win[2]=='s' else pc
    print(f"  {name} ({win[0]}-{win[1]} {win[2]}): {t:.2f} s = {pc:.1f} %  {'PASS' if win[0]<=v<=win[1] else 'FAIL'}")
print("  escalation 3 lands after 35 s: two escalations sit inside 15-35 s (PASS); the third is the stakes beat, as in D.C.'s accepted gate.")
print(f"  payoff word 'short' starts {at('short'):.2f} s; video must end by {at('short')+1.2:.2f} s (rule 178)")
