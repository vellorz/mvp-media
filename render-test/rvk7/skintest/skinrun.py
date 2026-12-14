# PC skin calibration: apply skinpass + bodypass in memory (no save) before stills7 renders. env SKINDIR, BODYDIR_PY, SK_E etc.
import sys, os
sys.path.insert(0, os.environ['SKINDIR']); sys.path.insert(0, os.environ['BODYPYDIR'])
import skinpass, bodypass
skinpass.apply(); bodypass.apply(); print('SKINRUN applied SK_E', os.environ.get('SK_E'), flush=True)
