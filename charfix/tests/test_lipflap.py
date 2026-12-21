"""lipflap check: passes on Rick's measured timing, fails the owner's fault (quoted line with a shut mouth), passes our planner."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..'), os.path.join(HERE, '..', 'checks')]
import lipplan
import lipflap as LC

LINE = dict(ch='monk', text='I can bake', words=[[566, 570, False], [571, 574, False], [575, 580, True]])
Q = dict(fps=30, lines=[LINE])
CH = 'S05_monk'


def tl_from(shapes, f0=560, f1=600, key='neutral'):
    d = {}
    for f in range(f0, f1 + 1):
        s = shapes.get(f)
        d[f] = '%s_d_%s' % (CH, key) + ('+t%s' % s if s else '')
    return {CH: d}


def test_rick_numbers_pass():
    # Rick #35 "Are you insane?" (Q16): 7 changes in 1.0 s, holds 2-10 f; here a 13 f line, ~6 changes/s
    seq = 'DDDDLLLOOOOTTTPP'; shapes = {568 + i: c for i, c in enumerate(seq)}
    assert LC.judge(tl_from(shapes), Q)['verdict'] == 'PASS'


def test_rick_held_last_word_passes():
    # Rick #22 (Q16): 12 changes in 1.9 s, last word held as one shape ~0.6 s
    line = dict(ch='monk', text='Are we fighting them or grating cheese?',
                words=[[313, 318, False], [319, 322, False], [323, 330, False], [331, 334, False], [335, 337, False],
                       [338, 347, False], [348, 368, True]])
    runs = [('D', 4), ('O', 5), ('T', 3), ('L', 6), ('P', 4), ('D', 5), ('C', 3), ('O', 4), ('L', 3), ('T', 18)]
    shapes, f = {}, 315
    for c, n in runs:
        for g in range(f, f + n): shapes[g] = c
        f += n
    rep = LC.judge(tl_from(shapes, 300, 380), dict(fps=30, lines=[line]))
    assert rep['verdict'] == 'PASS', rep


def test_shut_mouth_fails():
    rep = LC.judge(tl_from({}), Q)
    assert rep['verdict'] == 'FAIL' and 'mouth moves' in rep['lines'][0]['why'][0]


def test_pingpong_and_slow_fail():
    assert LC.judge(tl_from({568 + i: 'DL'[i % 2] for i in range(13)}), Q)['verdict'] == 'FAIL'
    assert LC.judge(tl_from({568 + i: 'DDDDDDDDDDDLLLL'[i] for i in range(15)}), Q)['verdict'] == 'FAIL'
    assert LC.judge(tl_from({568 + i: 'DDOOTTLLPPDDOOTT'[i] for i in range(16)}), Q)['verdict'] == 'FAIL'   # 2 f flicker


def test_talk_outside_quote_fails():
    shapes = {568 + i: c for i, c in enumerate('DDDDLLLOOOOTTTPP')}
    shapes[590] = 'D'; shapes[591] = 'O'
    assert LC.judge(tl_from(shapes), Q)['verdict'] == 'FAIL'


def test_planner_passes():
    for li, line in enumerate([LINE, dict(ch='monk', text='burnt', words=[[1069, 1072, False]]),
                               dict(ch='monk', text='Sweets? From a monk? Nobody will buy that.',
                                    words=[[674, 690, True], [700, 704, False], [705, 708, False], [709, 716, False], [740, 752, False]])]):
        plan = lipplan.schedule(line, seed=li)
        shapes = {f: v[0] for f, v in plan.items()}
        tl = tl_from(shapes, min(plan) - 5, max(plan) + 5)
        rep = LC.judge(tl, dict(fps=30, lines=[line]))
        assert rep['verdict'] == 'PASS', rep


def test_quotes_from_words():
    words = [{'word': w, 'start': i * 0.3, 'end': i * 0.3 + 0.25} for i, w in enumerate('he knocked, and said, I can bake. The'.split())]
    L = lipplan.quotes(words, [{'ch': 'monk', 'text': 'I can bake'}])
    assert L[0]['i0'] == 4 and L[0]['f0'] == 36
    assert any(s['text'] == 'I can bake.' for s in lipplan.suggest(words))
