### Cast parser complete
Next up is beat extraction. Verify with `python -m py_compile shotspec.py`.
### Beat extraction complete
Next up is turn and walk cues. Verify with `python -m py_compile shotspec.py`.
### Turnplan and walks complete
Next up is camera parsing. Verify with `python -m py_compile shotspec.py`.
### Camera parsing complete
Next up is prop intervals. Verify with `python -m py_compile shotspec.py`.
### Prop intervals complete
Next up is word alignment. Verify with `python -m py_compile shotspec.py`.
### Word timing and CLI complete
Next up is unit tests. Verify with `python -m py_compile shotspec.py`.
### Tests green
Five tests passed with python -m unittest -v. Next run the full plan.
### Final run complete
Verified 25 camera references. Rebuild with python shotspec.py --plan ../inputs/plan/shotplan.json --out shotspec.json
### DONE
Compiler, tests and shotspec.json ready. Missing Rick fields use null.
