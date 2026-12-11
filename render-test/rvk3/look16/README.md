look16 (faces/costumes thread, Dec 11): drop-in replacement for 7vfm7p render-test/rvk7/look/ (eyeline.py LOOKDIR).
Bug: fh16.head passed every P= call straight through (meant for face2 probes P={'only':..}), so lookcards.py (P={'look':..})
built look cards WITHOUT fh16 moustaches. v6 S12 gent (guestM, approved spiral_handlebar_tycoon) had no moustache f800-f870.
Fix costumes16/fhair/fh16.py: only P with 'only' passes through. Regenerated all 31 with the motion thread's lookcards.py:
8 guestM cards changed (moustache back), the other 23 are pixel-identical to look/.
