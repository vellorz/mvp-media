"""interiorband.py (track S2): measure our interior stills with the SAME per-frame metrics as Rick's interior band
(astra/report.py measure(): frame resized to 480x854, BT.709 luma p10/p50/p90 on 8-bit, mean HSV saturation,
Lab b* lit (>= p70 luma) minus shadow (<= p30), plain-wall proxy) and compare to astra/rick_interiors.json p10..p90.
  python interiorband.py IMG [IMG ...]    -> table + PASS/WARN per metric (inside Rick p10-p90 = PASS)
Self-test on Rick: the band is built from these exact metrics on 116 Rick interior frames, so by construction ~80 % of
Rick frames sit inside p10-p90 per metric (rule 698 note: an advisory band, not a hard gate; bare sets without
characters read higher on plain wall)."""
import sys, os, json, numpy as np, cv2 as c
HERE = os.path.dirname(os.path.abspath(__file__))
BAND = json.load(open(os.path.join(HERE, "astra", "rick_interiors.json")))["aggregate"]["percentiles"]
KEYS = ["luma_p10", "luma_p50", "luma_p90", "saturation", "delta_b", "plain_wall_pct"]

def measure(path):
    im = c.resize(c.imread(path), (480, 854), interpolation=c.INTER_AREA)
    y = im.astype("f") @ np.array([.0722, .7152, .2126], "f")
    p, q, r, s, t = np.percentile(y, [10, 30, 50, 70, 90])
    hsv = c.cvtColor(im, c.COLOR_BGR2HSV); lab = c.cvtColor(im, c.COLOR_BGR2LAB)
    out = dict(luma_p10=p, luma_p50=r, luma_p90=t, saturation=hsv[:, :, 1].mean() / 255)
    out["delta_b"] = lab[:, :, 2][y >= s].mean() - lab[:, :, 2][y <= q].mean()
    blocks = y[:560].reshape(35, 16, 30, 16); mask = blocks.std((1, 3)) < 5; mask[19:, 7:23] = False
    n, lb, st, _ = c.connectedComponentsWithStats(mask.astype("uint8"), connectivity=4)
    out["plain_wall_pct"] = 100 * 256 * sum(int(a) for a in st[1:, 4] if a >= 12) / y.size
    return {k: float(v) for k, v in out.items()}

if __name__ == "__main__":
    print("| still | " + " | ".join(KEYS) + " |"); print("|---|" + "---:|" * len(KEYS))
    print("| Rick p10/med/p90 | " + " | ".join(f"{BAND[k]['p10']:.2f}/{BAND[k]['median']:.2f}/{BAND[k]['p90']:.2f}" for k in KEYS) + " |")
    for f in sys.argv[1:]:
        m = measure(f); cells = []
        for k in KEYS:
            ok = BAND[k]["p10"] <= m[k] <= BAND[k]["p90"]; cells.append(f"{m[k]:.2f}{'' if ok else ' !'}")
        print(f"| {os.path.basename(f)} | " + " | ".join(cells) + " |")
