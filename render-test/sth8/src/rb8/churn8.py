# ===== sth8 expression churn (owner Dec 4 item 7: "many more facial expressions, changing every couple of frames like Rick") =====
# Inside every held face (not talk shapes, turns or blinks) the face flicks to a sibling of the same feeling for 4-8 f every 8-16 f, then back:
# a laugh breathes through happy / grin / cry-laugh, anger through squint / shout, worry through nervous / wince.
_SIB = {'laugh': ['cry_laugh', 'happy', 'grin', 'laugh_open'], 'cry_laugh': ['laugh', 'happy', 'grin'], 'happy': ['grin', 'smile', 'open_smile', 'content'],
        'smile': ['happy', 'content', 'open_smile', 'smug'], 'grin': ['happy', 'smug_grin', 'open_smile'], 'open_smile': ['happy', 'grin', 'smile'],
        'proud': ['smug', 'content', 'happy', 'smile'], 'content': ['smile', 'proud', 'happy'], 'smug': ['smug_grin', 'side_eye', 'skeptical', 'wink'],
        'smug_grin': ['smug', 'grin', 'side_eye'], 'determined': ['squint', 'smug', 'stern'], 'angry': ['angry_squint', 'shout', 'annoyed', 'frown'],
        'angry_squint': ['angry', 'shout', 'wince'], 'shout': ['angry_squint', 'angry'], 'annoyed': ['frown', 'side_eye', 'closed_annoyed', 'skeptical'],
        'stern': ['skeptical', 'annoyed', 'squint', 'deadpan'], 'frown': ['annoyed', 'sad', 'sigh'], 'sad': ['sigh', 'frown', 'worried'], 'sigh': ['sad', 'closed_annoyed', 'frown'],
        'surprise': ['shock', 'startle', 'stunned', 'open_smile'], 'shock': ['surprise', 'startle', 'stunned', 'panic'], 'stunned': ['shock', 'surprise', 'startle'],
        'worried': ['nervous', 'wince', 'sad'], 'nervous': ['worried', 'wince', 'panic'], 'panic': ['nervous', 'shock', 'wince'], 'skeptical': ['side_eye', 'squint', 'deadpan'],
        'side_eye': ['skeptical', 'smug', 'deadpan'], 'deadpan': ['side_eye', 'skeptical', 'neutral'], 'neutral': ['deadpan', 'smile', 'look_up'], 'manic_grin': ['grin', 'laugh', 'smug_grin'],
        'wince': ['squint', 'nervous', 'angry_squint'], 'squint': ['determined', 'skeptical', 'wince'], 'look_up': ['surprise', 'open_smile', 'neutral'], 'sleepy': ['asleep', 'deadpan'], 'asleep': ['sleepy']}
_CH = 0
def churn(ch):
    global _CH
    a, b = ch['rng']; seq = sorted(ch['faces'], key=lambda x: x[0]); add = []; rr = random.Random(sum(map(ord, ch['inst'])))
    for i, (f, k) in enumerate(seq):
        nx = seq[i + 1][0] if i + 1 < len(seq) else b
        if '@' in k or '~' in k or k.startswith(('talk', 'blink')) or k == 'rage' or nx - f < 18: continue
        sib = [x for x in _SIB.get(k, []) if x in ch['F']]
        if not sib: continue
        t = f + rr.randint(8, 14)
        while t + 10 < nx:
            d = rr.randint(4, 8); add += [(t, rr.choice(sib)), (t + d, k)]; t += d + rr.randint(8, 16)
    ch['faces'] += add; _CH += len(add) // 2
for a in ALL: churn(a)
print('CHURN flicks', _CH)
