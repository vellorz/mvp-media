# Amsterdam NEW hat: mitre3d [INFERRED; no Rick mitre on file. Built with Rick's hat3d language: thick plum ink, flat cel shadow on the
# right third, one highlight stripe, sits low on the head with the brim band over the hairline like Rick #23 top hat]
from PIL import Image

def install(X):
    X.HEADROOM['mitre3d'] = 256
    orig = X.hat3d_layer
    def hat3d_layer(name, col, K, tilt=0, dx=0, col2=None, top=0, bottom=0):
        if name != 'mitre3d': return orig(name, col, K, tilt, dx, col2, top, bottom)
        L = X._L(top, bottom); col = tuple(col)[:3] + (255,); sh = X.dk_(col, 0.72); W = 20
        gold = tuple(col2 or (226, 184, 80))[:3] + (255,); gsh = X.dk_(gold, 0.78)
        by = 250
        # back point peeking behind the front (two-horned mitre seen 3/4), then the front shield
        back = X._cr([(330, by), (300, 40), (420, -120), (560, -190), (640, -40), (700, by)], 6)
        L.shapes([back], sh, K, W)
        front = X._cr([(250, by + 20), (236, 90), (300, -40), (470, -200), (512, -224), (560, -196), (724, -40), (788, 90), (774, by + 20), (512, by + 36)], 8)
        L.shapes([front], col, K, W)
        L.clipdraw([front], lambda dd: dd.polygon(L.p([(640, -260), (820, -260), (820, by + 60), (690, by + 60)]), fill=sh))          # cel shadow
        L.clipdraw([front], lambda dd: dd.polygon(L.p(X._cr([(220, by - 50), (512, by - 34), (804, by - 50)], 6, closed=False) + [(804, by + 60), (220, by + 60)]), fill=gold))  # brim band
        L.clipdraw([front], lambda dd: dd.polygon(L.p([(484, -230), (540, -230), (540, by), (484, by)]), fill=gold))                   # vertical orphrey
        L.line(X._cr([(240, by - 46), (512, by - 30), (784, by - 46)], 6, closed=False), K, 12)
        L.line([(484, -200), (484, by - 40)], K, 8); L.line([(540, -200), (540, by - 40)], K, 8)
        cross = [(486, -40), (538, -40), (538, 0), (590, 0), (590, 44), (538, 44), (538, 120), (486, 120), (486, 44), (434, 44), (434, 0), (486, 0)]
        L.poly(cross, gold, K, 10)
        L.line([(330, by - 80), (360, -10)], X._lt(col, 1.0, 60), 12)   # highlight stripe
        for x in (380, 640): L.ell([x - 14, by - 26, x + 14, by + 2], gsh, K, 6)   # jewels on the band
        lay = L.done().rotate(-tilt, resample=Image.BICUBIC, center=(X.CX, by + top), translate=(int(dx), 0))
        return lay, by
    X.hat3d_layer = hat3d_layer
