## CLI review and GATES complete
Next implement execution. Verify with python -B -c "import rungates as r; print(r.GATES)"
## Runner core complete
Next reports and CLI. Verify with python -B -c "import rungates as r; print(r.selected('walkphase', None))"
## CLI and report writers complete
Next stub tests. Verify with python rungates.py --help
## Tests green
Four tests passed after switching to inherited directory permissions. Next README. Verify with python -m unittest -v
## README complete
Next final verification and CLI inventory. Verify with python -m unittest -v
## DONE
python -m unittest -v passed 4 tests. No Blender, bpy or rendering executed. Scene arguments follow -- in Blender or the generated wrapper.

- M motionprobe scene OUT.json SHOTS=S06
- M blcollide scene --contacts --shots S06 --out OUT.json
- M walkphase python probe.json --shots S06
- M bodymotion python probe.json --shots S06
- M handprop python contacts.json
- M contactevents python probe.json [contacts.json] OUT.json
- M shouldergap scene OUT.json --shots S06
- M bpyrun helper only, python bpyrun.py -- blend script [args]
- C turnsync scene OUT.json with SHOTS or python timeline.json OUT.json
- C facealive scene OUT.json with SHOTS
- C facesanity scene frames cards.json OUT.json
- C headgap scene --out OUT.json
- C nosecheck python CARD_DIR --out OUT.json
- K camfollow_check scene camera_plan.json OUT.json or python SHOT.blend camera_plan.json OUT.json
- S lightonchar_check python measure probe.json FRAMES_DIR_OR_PNG --out OUT.json
