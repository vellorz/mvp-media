1. Locked boundaries by default and added take 2 word and SFX alignment.  
Next: Resolve opening subjects.  
Verify: `python -m py_compile shotspec.py`

2. Door subject resolves to the inside actor. Retained the opening cue at 564.  
Next: Flag missing Rick reference.  
Verify: `python -m py_compile shotspec.py`

3. S06 uses walk_follow with null reference and a structured warning.  
Next: Build track C keys.  
Verify: `python -m py_compile shotspec.py`

4. Track C uses kind A for simple yaw and holds. Frame 527 retains S06 +90, then 528 starts +45.  
Next: Build track M contacts.  
Verify: `python -m py_compile shotspec.py`

5. Track M uses right hands, four-frame taps and tuck, and knocks at 530/538/546.  
Next: Map camera subjects.  
Verify: `python -m py_compile shotspec.py`

6. Mapped recipe, monk and shop_door. Camera reference timings remain external metadata.  
Next: Run regression tests.  
Verify: `python -m py_compile shotspec.py`

7. Eleven tests passed including six new regressions.  
Next: regenerate and inspect deliverables.  
Verify: python -m unittest -v

8. Verified 25 locked shots, 1975 frames, ordered beats, prop intervals and three exports. S25 late step is not the entrance onset.
Next: handoff complete.
Verify: python shotspec.py --plan inputs/shotplan.json --words inputs/take2_final.words.json --camplan inputs/camera_plan.json --out shotspec.json

## DONE
11 tests passed on Python 3.13.15. Python 3.11 grammar checked via ast, no 3.11 runtime installed.
Files: shotspec.py, test_shotspec.py, shotspec.json, turnplan_S05-S07.json, contacts_S05-S07.json, camsubjects.json, PARTIAL.md.
Camera plan references retain their original timing. Only warning is S06 rick_ref_missing.
