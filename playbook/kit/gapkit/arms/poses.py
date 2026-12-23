"""poses.py: Rick's arm poses as hand places, and which two go together. For planning a scene, before anything is built.
  python3 -I poses.py man woman guard ...       -> a different pair for each person
Numbers: hand from shoulder in head widths, x away from the body, z up. Read by eye from the frames named; the elbow follows from armrule.py."""
import sys, hashlib
HEAD = .40
P = {   # name: (x, z, where seen: video@second)
    'rest':      (.00, -.72, '34@10, 35@8'),
    'hip':       (.05, -.45, '22@11, 04@25, 35@29'),
    'lamp low':  (.42, -.52, '34@7: lantern beside the leg'),
    'stick':     (.38, -.53, '34@10: something held beside the body'),
    'mug':       (.34, -.45, '04@23: L, upper arm straight down'),
    'mic':       (.49, -.36, '35@28: L, held up beside the face'),
    'hold out':  (.58, .18, '12@4: shows a key'),
    'wave':      (.20, .55, '34@37, 24@37'),
    'fist up':   (.42, .65, '35@28'),
    'chin':      (-.25, .12, '10@21: hand at the chin, elbow low'),
    'belly':     (-.37, -.54, '12@11, 12@49: hand on the belly or a phone'),
    'chest':     (-.05, -.27, '10@25: both hands on a card'),
    'table':     (.02, -.55, '34@37: hand flat on the table, elbow wide'),
}
PAIRS = [('rest', 'rest'), ('hip', 'hip'), ('hip', 'rest'), ('mic', 'hip'), ('wave', 'rest'), ('wave', 'hip'), ('fist up', 'rest'), ('lamp low', 'rest'), ('chin', 'rest'), ('stick', 'hip'), ('belly', 'rest'), ('chest', 'chest'), ('table', 'table'), ('hold out', 'rest'), ('mug', 'rest')]
# never two arms side by side holding different things (0 of 70 people); a turned body shows one arm unless both hands are on one thing


def spec(name, turned=False):
    """videokit arm spec for a pose"""
    x, z, _ = P[name]; return ('b', round((-.058 - x * HEAD) if turned else (.10 + x * HEAD), 3), round(.268 + z * HEAD, 3))


def deal(names):
    """one pair each, no pair twice while there are pairs left; same names, same answer"""
    used, out = set(), {}
    for n in names:
        i = int(hashlib.sha1(n.encode()).hexdigest(), 16) % len(PAIRS)
        while PAIRS[i] in used and len(used) < len(PAIRS): i = (i + 1) % len(PAIRS)
        used.add(PAIRS[i]); out[n] = PAIRS[i]
    return out


if __name__ == '__main__':
    for n, (a, b) in deal(sys.argv[1:] or ['man', 'woman', 'guard']).items(): print(f'{n}: {a} {spec(a)} | {b} {spec(b)}')
