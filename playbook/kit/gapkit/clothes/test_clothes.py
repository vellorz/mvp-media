"""test_clothes.py - do clothes turn with the person, and does outfitcheck.py see it when they don't? Draws three outfits on made-up body cards, the right way and the wrong way.
usage: python -I test_clothes.py       last line CLOTHESTEST OK | CLOTHESTEST FAIL n"""
import contextlib, io, os, sys, tempfile
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outfitcheck, tailor
from tailor import Outfit, VIEWS

GOLD = (214, 170, 70)
CAST = {
    "coat": lambda: Outfit((92, 104, 122)).collar("stand", (150, 30, 30)).seam(0).buttons(0, .16, .60, 5, GOLD).pocket(-38, .26).pocket(38, .26).belt(.66, (52, 40, 40), pouches=(-55, 34)).cloth("wool"),
    "baker": lambda: Outfit((70, 96, 140)).collar("shirt").workapron().cloth("linen"),
    "suit": lambda: Outfit((60, 54, 60)).collar("lapel", None, (170, 40, 40)).buttons(0, .46, .62, 3, GOLD).pocket(-36, .5).pocket(36, .5).medal(30, .2).lower(.8, (120, 110, 90)).cloth("twill"),
}
bad = 0


def say(ok, what):
    global bad; bad += not ok; print("ok  " if ok else "WRONG", what)


def check(*a):
    o = io.StringIO()
    with contextlib.redirect_stdout(o): r = outfitcheck.main(list(a))
    return r, o.getvalue()


with tempfile.TemporaryDirectory() as D:
    for v in VIEWS:
        a = np.zeros((420, 380, 4), np.uint8); w = {0: 118, 45: 108, 75: 98, 180: 118}[abs(int(v))]; cv2.ellipse(a, (190, 200), (w, 165), 0, 0, 360, (200, 200, 200, 255), -1); cv2.imwrite(f"{D}/blank_btop_y{v}.png", a)
    for n, make in CAST.items(): make().save(D, "blank", f"{D}/right", n)
    x = lambda v: np.average(np.arange(380), weights=(lambda q: ((q[..., 2].astype(int) - q[..., 0] > 90) & (q[..., 3] > 127)).sum(0) + 1e-9)(cv2.imread(f"{D}/mark/mark_btop_y{v}.png", -1)))
    Outfit((60, 90, 150)).box(0, .3, 20, .3, (214, 40, 40)).save(D, "blank", f"{D}/mark", "mark"); say(abs(x("+000") - 190) < 4 and x("+045") > 240 and x("-045") < 140 and x("+075") > 260 and x("-075") < 120, "a red mark on the front: middle at 0, right at +45 and +75, left at -45 and -75")
    r, o = check(f"{D}/right"); say(not r, "three outfits drawn the right way pass"); print(o if r else "", end="")
    for n in CAST:                                      # the same cards with left and right views exchanged = the fault of Dec 25
        os.makedirs(f"{D}/wrong_{n}")
        for v in VIEWS: os.link(f"{D}/right/{n}_btop_y{v}.png", f"{D}/wrong_{n}/{n}_btop_y{v.translate(str.maketrans('+-', '-+')) if v[1:] in ('045', '075') else v}.png")
        r, o = check(f"{D}/wrong_{n}"); say(r and "wrong side at +045, -045, +075, -075" in o, f"{n} turned the wrong way is named in all four views")
    os.makedirs(f"{D}/few"); os.link(f"{D}/right/coat_btop_y+000.png", f"{D}/few/coat_btop_y+000.png"); r, o = check(f"{D}/few"); say(r and "no card for +045" in o, "missing turned cards are named"); r, o = check(f"{D}/few", "--front", "coat"); say(not r, "--front lets a statue through")
print("CLOTHESTEST FAIL %d" % bad if bad else "CLOTHESTEST OK"); sys.exit(bool(bad))
