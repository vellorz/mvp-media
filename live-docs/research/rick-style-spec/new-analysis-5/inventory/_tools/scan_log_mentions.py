#!/usr/bin/env python3
"""Free-text check for thin/absent v6 actions: counts frame-log lines that mention the verb
anywhere (tables, prose, sound-event lists), so 'absent' is not just an artefact of the JSON.
Mentions are NOT occurrences; they are leads. Adds key 'log_text_mentions' to inventory.json.
Usage: python3 scan_log_mentions.py <new-analysis-2 dir> <inventory.json>"""
import re, sys, glob, os, json
VIDEOS = ['03_7xS87iActkU', '12_0m6G8pDtzNs', '04_Mz72MuPgnGY', '10_GM9UKnZ6JFw',
          '14_VS1Z_Q-Klt8', '22_i4hYq1oSXTg', '24_aD73kaL_PtY']
PAT = {
    'sneak': r'\b(sneak\w*|tiptoe\w*|creep\w*|stealth\w*|skulk\w*)\b',
    'run': r'\b(run|runs|running|ran|sprint\w*|dash(es|ing)?|charg(e|es|ing))\b',
    'stumble': r'\b(stumbl\w*|trip(s|ped|ping)?|stagger\w*)\b',
    'carry': r'\b(carr(y|ies|ied|ying))\b',
    'catch': r'\b(catch(es|ing)?|caught)\b',
    'wave': r'\b(wav(es|ing|ed)?)\b(?! wall| crest| lip)',
    'throw': r'\b(throw\w*|threw|toss\w*|hurl\w*)\b',
    'drop': r'\b(drops?|dropped|dropping|lets? go|releas\w*)\b',
    'sit': r'\b(sits?|sitting|sat|seated)\b',
    'push': r'\b(push(es|ed|ing)?|shov\w*)\b',
    'recoil': r'\b(recoil\w*|flinch\w*)\b',
}
def main(src, invp):
    out = {}
    for verb, rx in PAT.items():
        hits = []
        for v in VIDEOS:
            for f in sorted(glob.glob(os.path.join(src, v, 'frame-log_f*.md'))):
                for i, L in enumerate(open(f, encoding='utf-8')):
                    if re.search(rx, L, re.I):
                        hits.append(dict(video=v, file=os.path.basename(f), line=i + 1,
                                         text=re.sub(r'\s+', ' ', L.strip())[:300]))
        vids = sorted(set(h['video'] for h in hits))
        out[verb] = dict(lines=len(hits), videos=vids, sample=hits[:8])
        print(f"{verb:8s} lines={len(hits):3d} videos={[x[:2] for x in vids]}")
    inv = json.load(open(invp)); inv['log_text_mentions'] = dict(
        note='lines in frame-log_*.md matching the verb regex anywhere (incl. camera notes, VO quotes); leads only, not occurrences',
        patterns=PAT, results=out)
    json.dump(inv, open(invp, 'w'), indent=1, ensure_ascii=False)
if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
