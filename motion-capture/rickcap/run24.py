import cv2, numpy as np, json, sys
sys.path.insert(0,'/home/user/rickcap'); from track import analyse, draw
R = {}; tiles = []; hw = 110
for f in range(735, 766):
    im = cv2.imread(f'/home/user/cap/clip/r24_{f:04d}.png'); m = cv2.imread(f'/home/user/cap/seg24/mask_{f:05d}.png', 0)
    r = analyse(im, m, hw); R[f] = r
    if r.get('ok'): hw = 0.7*hw + 0.3*r['hw']
    o = draw(im, r); ys, xs = np.nonzero(m); cx, cy = int(xs.mean()), int(ys.mean()); s = int(2.6*hw)
    t = o[max(0,cy-int(1.6*s)):cy+int(1.6*s), max(0,cx-s):cx+s]; t = cv2.resize(t, (200, 320))
    cv2.putText(t, str(f), (4, 18), 0, .6, (0,255,0), 2); tiles.append(t)
    print(f, r.get('ok'), r.get('hw') and round(r['hw']), [(L['kind'], round(L['length']), round(L['attach_frac'],2)) for L in r.get('limbs', [])])
rows = [np.hstack(tiles[i:i+8] + [np.zeros_like(tiles[0])]*(8-len(tiles[i:i+8]))) for i in range(0, len(tiles), 8)]
cv2.imwrite('/home/user/cap/t24.jpg', np.vstack(rows)); json.dump(R, open('/home/user/cap/t24.json','w'))
