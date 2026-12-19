# Step C assembly: results.json (only what passed route 2: the choir/vocal-pad question) and hints_unverified.json
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import route2_instr as R
D = '/root/work/v2/listenA'
IDS = ['21_e9NoHjAXYIY', '22_i4hYq1oSXTg', '23_TRUkQ1wbV2E', '24_aD73kaL_PtY', '25_R-mWVMM-LAs', '10_GM9UKnZ6JFw', '14_VS1Z_Q-Klt8', 'BF_round3_small']
U = '[uncertain]'
res, hints, inst_raw = {}, {}, {}
def qsum(a, q, group=False):
    sp = a['spans']; wn = [k for k in sp if k != 'whole']
    get = (lambda s: sp[s]['groups'][q]) if group else (lambda s: sp[s]['q'][q]['yes'])
    d = dict(answer='yes' if get('whole') else 'no', windows_yes_share=round(sum(get(s) for s in wn) / len(wn), 2))
    if not group:
        x = sp['whole']['q'][q]
        if 'stems' in x: d['score'] = {s: v for s, v in x['stems'].items()}
        elif 'rate' in x: d['score'] = dict(events_per_s=x['rate'], drums_rel_db=sp['whole']['rel_db']['drums'])
        else: d['score'] = dict(band_share=x['band_share'], voiced_share=x['voiced_share'], bass_rel_db=sp['whole']['rel_db']['bass'])
    return d
for vid in IDS:
    am = R.analyse(f'{D}/sep_real/{vid}__music'); ao = R.analyse(f'{D}/sep_real/{vid}__original')
    inst_raw[vid] = dict(music=am, original=ao)
    h = json.load(open(f'{D}/real/{vid}.json'))
    res[vid] = dict(
        instruments={'choir or vocal pad': dict(**qsum(am, 'choir'), signal='Demucs htdemucs_6s on stems/music.wav',
                                                 on_original_wav=qsum(ao, 'choir'),
                                                 note='validated only on 2 synthetic choir items + 53 items without choir; speech was not in the known set [uncertain]')},
        genre_hints=[], mood_hints=[], sfx_events=[],
        not_validated='all other instrument questions, genre/mood, SFX types: see hints_unverified.json')
    ev = [dict(t=round(e['t'], 3), frame_30fps=int(round(e['t'] * 30)), kind=e.get('kind'), label=e.get('label'),
               level_over_bed_db=e.get('prominence_db'), contrast_db=e.get('contrast_db'), length_ms=e.get('length_ms'),
               band=e.get('band'), top_tag=(e['tags'][0] if e.get('tags') else None)) for e in (h['events'] or [])]
    hints[vid] = dict(
        status=U,
        instrument_questions_unvalidated={q: dict(**qsum(am, q), tag=U) for q in R.QS if q != 'choir'},
        coarse_groups_unvalidated={g: dict(**qsum(am, g, True), tag=U) for g in R.GROUPS},
        genre_hints_music_wav=dict(whole=h['music']['genre_whole'], tag=U), mood_hints_music_wav=dict(whole=h['music']['mood_whole'], tag=U),
        genre_mood_per_10s_window_music_wav=h['music']['windows'],
        genre_hints_original_wav=h['original']['genre_whole'], mood_hints_original_wav=h['original']['mood_whole'],
        genre_mood_per_10s_window_original_wav=h['original']['windows'],
        describe_music_wav=h['describe_music'],
        stem_levels_db_re_mix=dict(signal='Demucs htdemucs_6s on stems/original.wav (plain measurement; stem quality not validated)',
                                   levels=h['stem_levels_db_re_mix_original']),
        stem_levels_db_re_mix_music_wav={k: v['rel_db'] for k, v in am['spans'].items()},
        events=dict(source='earshot timeline detail high on stems/music.wav; times are measured, types are NOT validated', tag=U,
                    timeline_summary=h['timeline_summary'], n=len(ev), list=ev))
json.dump(res, open(f'{D}/results.json', 'w'), indent=1)
json.dump(hints, open(f'{D}/hints_unverified.json', 'w'), indent=1)
json.dump(inst_raw, open(f'{D}/route2_real_instr_raw.json', 'w'), indent=1)
L = ['# Listening A: results on the 8 videos (route 2)', '',
     'Only one field passed the known answers: the "choir or vocal pad" question (Demucs htdemucs_6s stems, CLAP z >= 2.0 on the other/vocals stem, stem >= -25 dB re mix). The pass rests on 2 synthetic choir items and 53 items with no choir, so it is weak evidence [uncertain]. Speech was not in the known set; the answer is taken on music.wav (voice already removed).', '',
     'Genre, mood, every other instrument question and every SFX type FAILED validation; their data is in hints_unverified.json, every entry [uncertain].', '',
     '| video | choir/vocal pad (music.wav) | windows yes | z other / vocals | on original.wav |', '|---|---|---|---|---|']
for vid in IDS:
    c = res[vid]['instruments']['choir or vocal pad']; s = c['score']
    L.append(f"| {vid} | {c['answer']} | {c['windows_yes_share']} | {s['other']['z']} / {s['vocals']['z']} | {c['on_original_wav']['answer']} ({c['on_original_wav']['windows_yes_share']}) |")
L += ['', '## Plain measurements (not validation-gated): Demucs stem levels on original.wav, dB re mix, whole file', '',
      '| video | drums | bass | other | vocals | guitar | piano | events (timeline) |', '|---|---|---|---|---|---|---|---|']
for vid in IDS:
    lv = hints[vid]['stem_levels_db_re_mix']['levels']['whole']
    L.append(f"| {vid} | {lv['drums']} | {lv['bass']} | {lv['other']} | {lv['vocals']} | {lv['guitar']} | {lv['piano']} | {hints[vid]['events']['n']} |")
L += ['', 'Stem levels measure how much energy Demucs put in each stem; the stem assignment itself is not validated (e.g. effects land in drums/other) [uncertain].']
open(f'{D}/results.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))
