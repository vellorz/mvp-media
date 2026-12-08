"""G168 shot planner: how Rick breaks one narrated sentence into shots and framings.

plan_sentence(sent, fps=30, style='dissolve', t_end=None) -> dict(shots=[...], framings=[...], joins=[...], notes=[...])
plan_script(sents, ...) -> list of plan_sentence results (t_end = next sentence's first word)

INPUT (one sentence)
  sent = dict(
    words   = [(t_sec, 'word'), ...]                 json3 onsets (verbplan.load_json3)
    clauses = [dict(                                   one per clause, in order (a quote line = one clause)
        at       = 'word'        first word of the clause (default: the sentence's first word)
        subject  = 'captain'     subject noun as spoken (pronouns ok: 'he')
        subj_kind= 'person'|'group'|'vehicle'|'place'|'object'       (default person)
        new_subject = bool       subject not the one on screen at the end of the previous clause / sentence
        place    = 'same'|'new'  does the clause happen somewhere the current camera cannot reach in one move
                                 (another room, inside vs outside, a POV, a new time)?   (default 'same')
        cls      = verbplan class or None ('phone', 'reach', 'take', 'airborne', ...)   (camera via plan92.camplan)
        anchor   = word the class keys on (default: verb or object)
        verb     = 'turns'
        objects  = [('wheel', kind), ...]  kind: 'detail' | 'sign' | 'time' | 'prop' | 'screen'  -> insert (push in)
                                                 'set' | 'count' | 'group' | 'big'                   -> reveal (pull / crane out)
                                                 'person'                                            -> truck / pan to them
                                                 None                                                -> stays in the framing
        tone     = None | 'punch' | 'react' | 'neg' | 'quote' | 'explain'
    ), ...],
    turn = None   (auto: sentence-initial But/So/Then/...),   time = None (auto: Eventually/That night/...)
  )

OUTPUT
  joins    : [dict(type='cut', f) | dict(type='dissolve', start, full, len) | 'carry' (camera move instead of a join)]
  shots    : [dict(n, start_f, end_f, join_in, framings=[i...])]
  framings : [dict(shot, size W|M|C|ECU|I, shows, anchor, anchor_f, start_f, land_f, cam={camplan-style event}, src)]

RULES (G168, measured on 56 sentences from 10 Rick videos by eye + 173 sentences with verified joins; see
A/camera/G168_SHOT_PATTERN.md). A 'shot' is between joins; a 'framing' is a distinct frame the camera settles on.
  S1 A join only where the PLACE changes (new room / inside-outside / POV / time). A new subject or object in the same
     place is reached by a camera move (truck, pan, push, pull), not a cut.  (in-sample by eye: 19/24 mid-sentence joins sit
     at a place or POV change, 3 more at time passing; ~15 of 17 same-place clause changes are carried by a camera move)
  S2 Sentence onset: time word + new place -> 9 f dissolve centred on it (655); ELAPSED-time phrase ('5 minutes go by', 'a whole week went by',
     'that same week', 'at 3:00') at the same place -> NO join, the time passes inside the shot (relight, day/night cycle, face swaps: v2, from the OOS misses #06/#08/#11/#17); turn word + new place -> G143 turn_join; other new place
     -> rule 630 (cut 0 f on the first word / dissolve in on the first content noun); same place -> no join, the camera
     carries from the last framing to the new subject (39 % of sentences, all with a camera move).
  S3 Mid-sentence join: cut 0 f on the clause's conjunction or action verb; dissolve fully in on the clause's first content
     noun (start 6 f earlier).
  S4 Inside a shot, the camera lands on each named thing: detail/sign/time/prop -> push to an insert landing ON the noun;
     set/count/big -> pull or crane out landing on the noun (+4 f); a person in the same place -> truck/pan landing on
     their noun.
  S5 Ends: punch/react -> push to a close face starting on the last word, landing ~+10 f; neg -> one held reaction framing
     (nothing acted); quote -> one framing (speaker two-shot), no reframing; explain -> one take pushing through each part.
  S6 A sentence >= 7 s always has a join in Rick (7/7 verified): if none was planned, dissolve at the clause start
     nearest the middle.
  S7 First framing size: person -> M, group/vehicle/place -> W, object-first -> I; quotes M; inserts I; reactions C.
"""
import os, sys
_KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(_KIT, 'plan92'))
import camplan                      # noqa: E402  (G166 action camera)

TURN = {'but', 'so', 'then', 'and', 'still', 'instead', 'except', 'well', 'now', 'meanwhile'}
TIME = ('eventually', 'later', 'that night', 'the next morning', 'next morning', 'the next day', 'one day', 'that morning',
        'a few days', 'a week later', 'years later', 'soon', 'by morning', 'at first', 'now', 'meanwhile', 'that\'s when',
        'one rainy morning', 'the next week')
STOP = set('a an the he she it they them his her its their we you i to of in on at for and but so then now with into from by as '
           'is was are were be been has had have just that this who which what when where there while because even also still '
           'well instead except "'.split())
INSERT_KINDS = ('detail', 'sign', 'screen')   # v3 (G170 blind): 'time' and 'prop' no longer push to an insert: Rick shows a held prop / a clock
                                               # inside the running framing (blind: mirror, beers, bucket, '15 minutes' = 0/4 inserts; G168 OOS '5 minutes' = face swaps)
ENTRY = ('walks', 'walk', 'comes', 'come', 'enters', 'followed', 'drives', 'rides', 'runs', 'bursts', 'steps')   # v3: a new subject that ENTERS the running frame (G170 b06/b12, rule 9)
REVEAL_KINDS = ('set', 'count', 'group', 'big')
MAX_SHOT_S = 7.0
SIZE_OF = {'person': 'M', 'group': 'W', 'vehicle': 'W', 'place': 'W', 'object': 'I'}


def _n(w): return w.lower().strip('.,?!"\'')


import re as _re
_DUR = _re.compile(r"\b(go|goes|went|pass|passes|passed) by\b|\blater\b|\bsame (day|week|night)\b|^(but )?at \d|\b\d+ (minutes|hours|days)\b|\bwhole (week|day|night)\b"
                  r"|\bend of the (day|week|month|year|night)\b|\b(days|weeks|months|years) (later|go by|went by)\b|\bwithin a (week|month|year)\b")   # v3: G170 b13


def _duration(W):
    """v2: an ELAPSED-time phrase (5 minutes go by / a whole week went by / that same week / at 3:00) rather than a skip adverb."""
    return bool(_DUR.search(' '.join(_n(w) for t, w in W[:8])))


def _idx(words, token, after=-1):
    tok = _n(token)
    for i, (t, w) in enumerate(words):
        if t > after - 1e-6 and _n(w) == tok: return i
    raise KeyError(token)


def _first_content(words, i0):
    for i in range(i0, len(words)):
        if _n(words[i][1]) not in STOP: return i
    return i0


def _ev(type_, s, l, shape, target, src, zoom=None, pan=None):
    return dict(type=type_, start_f=s, land_f=l, shape=shape, peak=camplan.SHAPES.get(shape), magnitude=dict(zoom=zoom, pan=pan),
                frame_target=target, default=False, src=src)


def plan_sentence(sent, fps=30, style='dissolve', t_end=None):
    W = []
    for t, w in sent['words']:   # json3 segments can hold 2 words ('and the'): split them, 0.08 s apart; drop [music] tags
        for k, x in enumerate(w.split()):
            if not (x.startswith('[') and x.endswith(']')): W.append((t + 0.08 * k, x))
    F = lambda i: round(W[i][0] * fps)
    first = _n(W[0][1]); two = first + ' ' + _n(W[1][1]) if len(W) > 1 else first
    three = two + ' ' + _n(W[2][1]) if len(W) > 2 else two
    time_w = sent.get('time')
    if time_w is None:
        time_w = next((x for x in TIME if three.startswith(x) or two == x or first == x), None)
    turn = sent.get('turn')
    if turn is None and first in TURN: turn = first
    end_f = round((t_end if t_end is not None else W[-1][0] + 0.5) * fps)
    joins, fr, notes = [], [], []
    clauses = sent['clauses']
    # clause word positions
    cpos, after = [], -1
    for c in clauses:
        i = _idx(W, c['at'], after) if c.get('at') else 0
        cpos.append(i); after = W[i][0] + 1e-3
    # S6: long sentence with no planned place change -> one dissolve at the clause start nearest the middle
    if (end_f - F(0)) / fps >= MAX_SHOT_S and not any(c.get('place') == 'new' for c in clauses[1:]) and len(clauses) > 1:
        mid = (F(0) + end_f) / 2
        k = min(range(1, len(clauses)), key=lambda q: abs(F(cpos[q]) - mid))
        clauses = [dict(c) for c in clauses]; clauses[k]['place'] = 'new'; notes.append(f'S6: {round((end_f-F(0))/fps,1)} s sentence -> join at clause {k}')

    cur_f = F(0)

    def add(size, shows, anchor_i, ev, src, shot):
        fr.append(dict(shot=shot, size=size, shows=shows, anchor=W[anchor_i][1] if anchor_i is not None else None,
                       anchor_f=F(anchor_i) if anchor_i is not None else None, start_f=ev.get('start_f'), land_f=ev.get('land_f'), cam=ev, src=src))

    shot = 0
    for k, c in enumerate(clauses):
        i0 = cpos[k]; ic = _first_content(W, i0)
        kind = c.get('subj_kind', 'person')
        place = c.get('place', 'same')
        tone = c.get('tone')
        # ---------- join into this clause
        if k == 0:
            if time_w and _duration(W) and place != 'new':   # v2 (G168 OOS): elapsed time at the same place -> in-shot, no join
                joins.append(dict(type='carry', f=F(0), src='S2b: time passes at the same place -> relight or face swaps inside the shot (OOS #06/#08/#11/#17)'))
                notes.append('time phrase at the same place: relight / day-night cycle / face swaps in the running shot')
            elif time_w:
                f = F(0) + (len(time_w.split()) - 1) * 4
                joins.append(dict(type='dissolve', start=f - 4, full=f + 5, len=9, src='655: 9 f dissolve centred on the time word'))
            elif place == 'new' or tone == 'quote' and c.get('new_subject'):
                if turn and turn != 'and':
                    j = dict(type='cut', f=F(0) - 2) if style == 'cut' else dict(type='dissolve', start=F(0) + 3, full=F(0) + 13, len=10)
                    j['src'] = 'G143 turn_join (630)'
                else:
                    j = dict(type='cut', f=F(0)) if style == 'cut' else dict(type='dissolve', start=min(F(0) + 4, F(ic) - 4), full=F(ic), len=max(4, min(8, F(ic) - F(0) - 0)), src='630: in on the first content noun')
                    if j['type'] == 'dissolve': j['start'] = j['full'] - j['len']
                    j.setdefault('src', '630')
                joins.append(j)
            else:
                joins.append(dict(type='carry', f=F(0), src='S2: same place -> camera carries from the last framing (no join)'))
        elif place == 'new':
            shot += 1
            act = c.get('cls') in ('hit', 'strike', 'airborne', 'throw', 'startle', 'effort') or style == 'cut'
            if act:
                joins.append(dict(type='cut', f=F(i0), src='S3: cut 0 f on the conjunction / action verb'))
            else:   # fully in on the clause's subject (or place) noun; G168 in-sample: while->his, the guy next door, a wave, corner
                tgt = c.get('place_word') or c.get('subject')
                try: full = F(_idx(W, tgt, W[i0][0])) if tgt else F(ic)
                except KeyError: full = F(ic)
                joins.append(dict(type='dissolve', start=full - 6, full=full, len=6, src='S3: dissolve fully in on the clause subject/place noun'))
        # ---------- framings of this clause
        subj_i = _idx(W, c['subject'], W[i0][0]) if c.get('subject') and any(_n(w) == _n(c['subject']) for t, w in W[i0:]) else ic
        joined = k == 0 and joins[-1]['type'] != 'carry' or (k > 0 and place == 'new')
        if tone == 'quote':
            add('M', 'speaker two-shot (quote: one framing)', i0, _ev('drift', None, None, 'ease_in_out', 'speaker', 'S5 quote'), 'S5', shot)
            continue
        objs = c.get('objects') or []
        lead_obj = objs and objs[0][1] in INSERT_KINDS and _idx(W, objs[0][0], W[i0][0]) <= subj_i and k == 0
        if joined or k == 0 or c.get('new_subject'):
            if lead_obj:
                add('I', f'object first: {objs[0][0]}', _idx(W, objs[0][0], W[i0][0]), _ev('drift', None, None, 'ease_in_out', 'insert', 'S7 object-first'), 'S7', shot)
                objs = objs[1:]
                ev = _ev('truck', F(subj_i) - 8, F(subj_i), 'ease_in_out', f'{c.get("subject")} ({SIZE_OF.get(kind, "M")})', 'S1/S4: move to the subject')
                add(SIZE_OF.get(kind, 'M'), f'subject {c.get("subject")}', subj_i, ev, 'S4', shot)
            elif joined or k == 0:
                ev = _ev('drift', None, None, 'ease_in_out', 'subject', 'G74: shot drift / slow push') if joined else \
                     _ev('truck', F(subj_i) - 8, F(subj_i), 'ease_in_out', 'the new subject', 'S2 carry: move from the last framing to the subject')
                add(SIZE_OF.get(kind, 'M'), f'subject {c.get("subject")}' + (f' + {c.get("verb")}' if c.get('verb') else ''), subj_i, ev, 'S7', shot)
            elif _n(c.get('verb') or '') in ENTRY or _n(W[i0][1]) in ENTRY:   # v3: the new subject walks into the running frame, no reframing
                fr[-1].setdefault('enters', []).append(c.get('subject')); fr[-1]['shows'] += f' (+ {c.get("subject")} enters)'
            else:   # new subject in the same place
                ev = _ev('truck', F(subj_i) - 8, F(subj_i), 'ease_in_out', f'{c.get("subject")}', 'S1: same place, new subject -> truck/pan to them')
                add(SIZE_OF.get(kind, 'M'), f'subject {c.get("subject")}', subj_i, ev, 'S1', shot)
        # action class camera (plan92/camplan, rule 634 + G162)
        if c.get('cls'):
            a_i = _idx(W, c.get('anchor') or c.get('verb') or W[ic][1], W[i0][0])
            ce = camplan.cam_event(c['cls'], c.get('style'), F(a_i), F(a_i), c.get('a', {}), W, fps)
            if ce.get('type') not in ('drift', 'hold'):
                tgt = ce.get('frame_target', '') or ''
                size = 'ECU' if 'ECU' in tgt else ('C' if 'close' in tgt.lower() else ('W' if 'wide' in tgt.lower() else 'M'))
                add(size, f'{c["cls"]} action camera: {tgt}', a_i, ce, 'camplan (634/G162)', shot)
            else:
                fr[-1].setdefault('action', []).append(dict(cls=c['cls'], cam=ce))   # the action plays inside the current framing
        if tone == 'neg':
            fr[-1]['size'] = 'C' if fr[-1]['size'] == 'M' else fr[-1]['size']; fr[-1]['shows'] += ' (neg: held reaction, nothing acted)'
            continue
        for (o, okind) in objs:
            oi = _idx(W, o, W[i0][0])
            if fr and fr[-1]['anchor_f'] == F(oi): continue   # v2: same word already framed
            if okind in INSERT_KINDS:
                add('I', f'insert: {o}', oi, _ev('push', F(oi) - 14, F(oi), 'slow_build', f'insert on {o} (fills ~half the frame)', 'S4 push to the object noun'), 'S4', shot)
            elif okind in REVEAL_KINDS:
                add('W', f'reveal: {o}', oi, _ev('pull', F(oi) - 12, F(oi) + 4, 'ease_in_out', f'wide on {o}', 'S4 pull/crane out to the set/count noun (G145 counts)'), 'S4', shot)
            elif okind == 'person':
                add('M', f'person: {o}', oi, _ev('truck', F(oi) - 8, F(oi), 'ease_in_out', o, 'S4 truck/pan to the person'), 'S4', shot)
        if tone == 'react' and k == len(clauses) - 1:   # v3: 'punch' no longer adds a push to C (G170 blind: 0/7 punch tags ended on C)
            li = len(W) - 1
            add('C', f'reaction: {c.get("subject")} face', li, _ev('push', F(li), F(li) + 10, 'slow_build', 'close on the face', 'S5 punch/react push after the last word'), 'S5', shot)
    # shots: from joins
    shots, sstart = [], (joins[0].get('start', joins[0].get('f')) if joins and joins[0]['type'] != 'carry' else F(0))
    mid = [j for j in joins[1:]]
    bounds = [sstart] + [j.get('f', j.get('start')) for j in mid] + [end_f]
    for n in range(len(bounds) - 1):
        shots.append(dict(n=n, start_f=bounds[n], end_f=bounds[n + 1] - 1 + (mid[n]['len'] if n < len(mid) and mid[n]['type'] == 'dissolve' else 0),
                          join_in=joins[0] if n == 0 else mid[n - 1], framings=[i for i, f in enumerate(fr) if f['shot'] == n]))
    return dict(joins=joins, shots=shots, framings=fr, notes=notes, turn=turn, time=time_w)


def plan_script(sents, fps=30, style='dissolve'):
    out = []
    for i, s in enumerate(sents):
        te = sents[i + 1]['words'][0][0] if i + 1 < len(sents) else None
        out.append(plan_sentence(s, fps, style, te))
    return out


def summary(p):
    sz = '>'.join(f['size'] for f in p['framings'])
    js = ', '.join(f"{j['type']}@{j.get('f', j.get('full'))}" for j in p['joins'])
    return f"{len(p['shots'])} shot(s), {len(p['framings'])} framing(s) [{sz}]; joins: {js}"


if __name__ == '__main__':
    # Rick #02 14.24-22.24 (the G163 integration beat): two sentences
    sys.path.insert(0, os.path.join(_KIT, 'plan92')); from verbplan import load_json3
    w = load_json3('/root/gap/rick/02_HxqtHI62otM.en-orig.json3', 14.2, 22.2)
    s1 = dict(words=[x for x in w if x[0] < 16.3], clauses=[dict(subject='he', place='new', verb='gives')])
    s2 = dict(words=[x for x in w if x[0] > 16.3], clauses=[
        dict(subject='prisoner', subj_kind='person', verb='goes'),
        dict(at='after', subject='minutes,', objects=[('minutes,', 'prop')]),
        dict(at='and', subject='he', new_subject=True, place='new', verb='waits', objects=[('door', None)])])
    for p in plan_script([s1, s2]):
        print(summary(p))
        for f in p['framings']: print('   ', f['shot'], f['size'], f['shows'], f['anchor'], f['anchor_f'], f['cam']['type'], f['cam'].get('start_f'), f['cam'].get('land_f'))
