"""Summarise audiotag JSONs: instruments, genres/moods, SFX classes (windows >= .15, counted once per run). usage: audsum.py JSON..."""
import json,sys,numpy as np,csv,os
from panns_inference import labels
L=list(labels); idx={l:i for i,l in enumerate(L)}
INS=['Piano','Electric piano','Organ','Electronic organ','Hammond organ','Guitar','Acoustic guitar','Electric guitar','Bass guitar','Steel guitar, slide guitar','Banjo','Ukulele','Mandolin','Sitar','Harp','Drum','Drum kit','Snare drum','Bass drum','Drum machine','Hi-hat','Cymbal','Tambourine','Rattle (instrument)','Wood block','Timpani','Glockenspiel','Marimba, xylophone','Vibraphone','Mallet percussion','Steelpan','Bell','Tubular bells','Jingle bell','Brass instrument','Trumpet','Trombone','French horn','Tuba','Bowed string instrument','Violin, fiddle','Cello','Double bass','Pizzicato','String section','Orchestra','Flute','Clarinet','Saxophone','Oboe','Bassoon','Harmonica','Accordion','Bagpipes','Synthesizer','Sampler','Harpsichord','Whistling','Choir','Theremin','Scratching (performance technique)','Plucked string instrument','Keyboard (musical)','Percussion','Didgeridoo','Shofar','Zither','Tabla','Gong','Chime','Wind chime','Music box' if 'Music box' in idx else 'Chime']
GEN=[l for l in L if l.endswith(' music') or l in ('Jazz','Funk','Disco','Reggae','Ska','Swing music','Blues','Country','Bluegrass','Rock and roll','Punk rock','Grunge','Heavy metal','Hip hop music','Dubstep','Drum and bass','House music','Techno','Trance music','Electronica','Lullaby','Soundtrack music','Theme music','Jingle (music)','Background music','A capella','Opera','Salsa music','Flamenco','Polka' if 'Polka' in idx else 'Jazz')]
NONSFX=set(INS+GEN+['Music','Musical instrument','Speech','Male speech, man speaking','Female speech, woman speaking','Narration, monologue','Conversation','Silence','Inside, small room','Inside, large room or hall','Inside, public space','Outside, urban or manmade','Outside, rural or natural','Reverberation','Echo','Noise','Sound effect','Singing','Song','Child speech, kid speaking','Beat','Rhythm','Tick-tock','Tick','Hum','Ice cream truck, ice cream van','Strum','Bowed string instrument'])
rows=[]
for fn in sys.argv[1:]:
    d=json.load(open(fn)); name=os.path.basename(fn)[:-5]
    W=d['win_top']; n=len(W); dur=n*0.5+0.5
    mw=dict(d['mean_win'])
    ins=sorted([(l,v) for l,v in mw.items() if l in INS],key=lambda x:-x[1])[:6]
    gen=sorted([(l,v) for l,v in mw.items() if l in GEN],key=lambda x:-x[1])[:4]
    ev=[];last={}
    for t,w in enumerate(W):
        for l,p in w:
            if l in NONSFX or p<0.15: continue
            if last.get(l,-9)>=t-1: last[l]=t; continue
            last[l]=t; ev.append((t*0.5,l))
    cats={}
    for _,l in ev: cats[l]=cats.get(l,0)+1
    top=sorted(cats.items(),key=lambda x:-x[1])[:8]
    rows.append((name,round(len(ev)/dur*10,1),ins,gen,top))
    print(f"{name[:12]:12s} SFX/10s {len(ev)/dur*10:4.1f} | INS {', '.join(f'{l} {v:.2f}' for l,v in ins[:5])} | GEN {', '.join(f'{l} {v:.2f}' for l,v in gen[:3])} | SFX {', '.join(f'{l} {c}' for l,c in top)}")
