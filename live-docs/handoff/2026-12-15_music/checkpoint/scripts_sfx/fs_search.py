# usage: python3 -I fs_search.py "<query>" <maxdur> <n>  -> JSON list of CC0 freesound results (sorted by downloads)
import sys, re, json, subprocess, urllib.parse, html
q, maxdur, n = sys.argv[1], float(sys.argv[2]), int(sys.argv[3])
f = 'license:"Creative Commons 0" duration:[0.1 TO %s]' % maxdur
url = 'https://freesound.org/search/?' + urllib.parse.urlencode({'q': q, 'f': f, 's': 'Downloads (most first)'})
h = subprocess.run(['curl', '-s', '-m', '40', '-L', url], capture_output=True, text=True).stdout
out = []
for m in re.finditer(r'data-sound-id="(\d+)"\s+data-username="([^"]+)".*?data-mp3="([^"]+)".*?data-title="([^"]*)"\s+data-duration="([\d.]+)".*?data-num-downloads="(\d+)"', h, re.S):
    sid, user, mp3, title, dur, dls = m.groups()
    out.append(dict(id=sid, user=user, title=html.unescape(title), dur=float(dur), downloads=int(dls),
                    page='https://freesound.org/people/%s/sounds/%s/' % (user, sid), mp3=mp3.replace('-lq.mp3', '-hq.mp3')))
print(json.dumps(out[:n]))
