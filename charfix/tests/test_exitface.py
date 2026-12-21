import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'checks'))
import exitface as X
E = lambda seen, end=40, walk=(195, 271): {'fps': 30, 'exits': [{'char': 's', 'action_end': end, 'walk': list(walk), 'seen': list(seen)}]}


def test_back_then_side_fails_without_a_limit(): assert X.judge(E([]))['verdict'] == 'FAIL'
def test_face_before_the_action_ended_does_not_count(): assert X.judge(E(range(0, 41)))['verdict'] == 'FAIL'
def test_no_limit_is_never_a_pass(): assert X.judge(E(range(60, 120)))['verdict'] == 'NOT PROVEN'
def test_limit(): assert [X.judge(E(range(60, 60 + n)), .5)['verdict'] for n in (14, 15)] == ['FAIL', 'PASS']
def test_broken_run_does_not_add_up(): assert X.judge(E([*range(60, 70), *range(80, 90)]), .5)['verdict'] == 'FAIL'
def test_unlisted_action_is_review(): assert X.judge(E([], None))['verdict'] == 'REVIEW'
def test_nothing_to_judge_is_not_a_pass(): assert X.judge({'exits': []})['verdict'] == 'NO WALK-OUTS'


def test_fit_uses_odd_videos_and_tests_on_even():
    row = lambda v, n: dict(video='#%d' % v, fps=30, face_first=100 if n else None, face_last=99 + n if n else None)
    r = X.fit([row(v, 15 if v % 2 else 20) for v in range(1, 15)])
    assert r['limit_s'] == .5 and r['test_videos'] == 7 and r['proven']
    assert not X.fit([row(v, 15 if v % 2 else 0) for v in range(1, 15)])['proven']
