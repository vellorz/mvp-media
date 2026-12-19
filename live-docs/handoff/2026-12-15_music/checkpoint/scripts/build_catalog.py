import json, os, subprocess, urllib.parse
M='/tmp/lib/music'; S='/tmp/lib/scripts'
CC0='https://creativecommons.org/publicdomain/zero/1.0/'
def probe(p):
    o=subprocess.run(['ffprobe','-v','quiet','-show_entries','format=duration:format_tags=artist','-of','json',p],capture_output=True,text=True).stdout
    d=json.loads(o).get('format',{}); return round(float(d.get('duration',0)),1), (d.get('tags') or {}).get('artist')
cat=[]
for listf,page2 in (('freepd_pick.txt',False),('freepd_page2_pick.txt',True)):
    for line in open(f'{S}/{listf}'):
        line=line.strip()
        if not line: continue
        path,style=line.split('|'); fn=os.path.basename(path); fp=f'{M}/freepd/{fn}'
        if not os.path.exists(fp): continue
        dur,art=probe(fp)
        if art: art=art.replace(', CinematicWaves.com','')
        e=dict(file=f'freepd/{fn}',title=fn[:-4],artist=art or 'unknown (FreePD contributor)',
               source_url='https://archive.org/download/freepd/'+urllib.parse.quote(path),
               licence='CC0 1.0 / public domain dedication (FreePD.com)',licence_url=CC0,
               licence_source='FreePD.com (closed) mirrored at https://archive.org/details/freepd; CC0 restated in https://archive.org/details/abook-music-freepd-cc0 (ATTRIBUTION.txt)',
               tier='CC0',duration_s=dur,style_guess=style+(' (FreePD category: '+path.split('/')[0]+')'))
        if page2: e['note']='From FreePD "page 2" section; archive mirror has no per-file licence field - verify CC0 before publishing'
        if fn in ('Baltic Levity.mp3','Cartoon Pizzicato.mp3',"Fenster's Explanation.mp3"):
            e['note']='Kevin MacLeod track also sold/licensed CC-BY on incompetech (ISRC in tags); FreePD copy offered as public domain - safest to credit anyway'
        cat.append(e)
oga=[('quirky_jazz.mp3','Quirky Jazz','spring-spring','quirky-jazz','CC0 (dual-licensed CC0 / OGA-BY 3.0; CC0 chosen)','quirky light jazz, long'),
('quirky_vendor_theme.mp3','Quirky Vendor Theme','bobjt','quirky-vendor','CC0 (dual-licensed CC0 / CC-BY 3.0; CC0 chosen)','quirky short loop'),
('detective_cucumber.mp3','Detective Cucumber','aroachifoundonmypillow','detective-cucumber','CC0','sneaky detective comedic'),
('catch_me_if_you_can.mp3','Catch Me If You Can','poinl','catch-me-if-you-can','CC0','quirky chase'),
('acoustic_comedy.mp3','Comedy Funny Background Song (acoustic comedy)','almitory','comedy-funny-background-song','CC0 (multi-licensed CC0/BY/BY-SA; CC0 chosen)','bright comedic acoustic'),
('mystery_exploration.mp3','CC0 Mystery (mystery exploration)','polygondan','cc0-mystery','CC0','light mystery loop'),
('the_fridge_is_hungry.ogg','The Fridge Is Hungry','congusbongus','the-fridge-is-hungry','CC0','quirky comedic'),
('harpsichord_flurry.ogg','Harpsichord Flurry','spring-spring','harpsichord-flurry','CC0','period harpsichord quirky'),
('deliberate_concealment.ogg','Deliberate Concealment','northivanastan','deliberate-concealment','CC0','sneaky pizzicato mystery'),
('recorder_jam.mp3','Recorder Jam','of-far-different-nature','recorder-jam','CC0','light woodwind folk loop'),
('bashing_the_bishop.mp3','Bashing the Bishop','mutantleg','bashing-the-bishop','CC0','comedic')]
for fn,t,a,slug,lic,st in oga:
    dur,_=probe(f'{M}/opengameart/{fn}')
    cat.append(dict(file=f'opengameart/{fn}',title=t,artist=a,source_url=f'https://opengameart.org/content/{slug}',licence=lic,licence_url=CC0,
        licence_source=f'https://opengameart.org/content/{slug}',tier='CC0',duration_s=dur,style_guess=st+' (not yet auditioned; may be game-music flavoured)'))
json.dump(cat,open(f'{M}/catalog.json','w'),indent=1,ensure_ascii=False)
print(len(cat))
