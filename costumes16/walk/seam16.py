"""seam16 (Dec 11 2026): PIL ImageDraw.line(..., joint='curve') with a wide stroke leaves pale 1-px seam ticks at every polyline joint
of a diagonal limb after the 2x downsample (seen on walk legs, pose legs, run legs). apply() reroutes wide multi-point lines to one
filled polygon (vertex-normal offsets) + round end caps. Only for the body/limb card generator process (bodycards16.py)."""
import math
from PIL import ImageDraw
MINW = 8
ON = [0]   # active only inside wrapped LEG functions (torso outlines, bands and gloss keep PIL lines: approved cards unchanged)


def _poly(d, P, col, w):
    r = w / 2.0; Q = [P[0]]
    for p in P[1:]:
        if math.hypot(p[0] - Q[-1][0], p[1] - Q[-1][1]) > 1.0: Q.append(p)
    if len(Q) < 2: return False
    n = []
    for i in range(len(Q)):
        a = Q[max(0, i - 1)]; b = Q[min(len(Q) - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1.0
        n.append((-dy / L * r, dx / L * r))
    left = [(x + u, y + v) for (x, y), (u, v) in zip(Q, n)]; right = [(x - u, y - v) for (x, y), (u, v) in zip(Q, n)]
    ImageDraw.ImageDraw.polygon(d, left + right[::-1], fill=col)
    for x, y in (Q[0], Q[-1]): ImageDraw.ImageDraw.ellipse(d, [x - r, y - r, x + r, y + r], fill=col)
    return True


def apply():
    if getattr(ImageDraw.ImageDraw, '_seam16', False): return
    ol = ImageDraw.ImageDraw.line

    def line(self, xy, fill=None, width=0, joint=None):
        try:
            P = [tuple(p) for p in xy] if xy and not isinstance(xy[0], (int, float)) else [(xy[i], xy[i + 1]) for i in range(0, len(xy), 2)]
        except Exception: P = None
        if ON[0] and joint == 'curve' and width >= MINW and P and len(P) >= 3 and fill is not None and _poly(self, P, fill, width): return
        return ol(self, xy, fill=fill, width=width, joint=joint)
    ImageDraw.ImageDraw.line = line; ImageDraw.ImageDraw._seam16 = True


def wrap(fn):
    def w(*a, **k):
        ON[0] += 1
        try: return fn(*a, **k)
        finally: ON[0] -= 1
    w.__name__ = getattr(fn, '__name__', 'w'); w.__wrapped__ = fn
    return w


def apply_legs(cast, *mods):
    """seam-free limbs for the leg-only card functions (walk/run/turned legs, pose legs)"""
    apply()
    for fn in ('walk_legs', 'walk2_legs', 'run_legs', 'turned_legs'):
        if hasattr(cast, fn): setattr(cast, fn, wrap(getattr(cast, fn)))
    for m in mods:
        if hasattr(m, 'pose_legs'): m.pose_legs = wrap(m.pose_legs)
