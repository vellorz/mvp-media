import os, sys, numpy as np, pytest
R = os.path.join(os.path.dirname(__file__), '..'); sys.path[:0] = [R, os.path.join(R, 'checks')]
import stancecards as SC, stancevary as SV
SP = dict(size=(1050, 800), top=410, sole=1033, hips=(344.5, 448.5), w=28, ink=(44, 25, 36))
P = lambda ch, card='S', gap=.3, dy=0., bend=0., hands=((0, -.5), (0, -.5)), shot='S01': dict(char=ch, shot=shot, frame=10, card=card, gap=gap, dy=dy, bend=bend, crossed=False, hands=hands)


@pytest.mark.parametrize('name', [n for n in SC.STANCES if n != 'crossed'])
def test_card_measures_as_asked_and_soles_are_level(name):
    m = SC.measure(SC.draw(SP, SC.STANCES[name])); assert abs(m['gap'] - SC.STANCES[name]['gap']) < .05 and m['dy'] < .01


def test_hip_ends_never_move():
    tops = {tuple(np.flatnonzero(np.diff(np.r_[0, (SC.draw(SP, s)[424, :, 3] > 128).astype(int), 0]))[:1] // 4) for s in SC.STANCES.values()}
    assert max(tops)[0] - min(tops)[0] <= 1


def test_walk_card_at_rest_fails(): assert SV.judge([P('a', 'blegsw1')])['verdict'] == 'FAIL'
def test_twins_fail_but_other_arms_pass():
    assert SV.judge([P('a'), P('b')])['verdict'] == 'FAIL'
    assert SV.judge([P('a'), P('b', hands=((-.4, -.1), (0, -.5)))])['verdict'] == 'PASS'
def test_same_person_in_two_shots_is_not_a_twin(): assert SV.judge([P('S01_a'), P('S02_a', shot='S02')])['verdict'] == 'PASS'
def test_rick_even_videos_pass_apart_from_the_strapped_riders():
    f = SV.judge(SV.rick(False))['fail']; assert len(f) == 1 and '28C' in f[0]
