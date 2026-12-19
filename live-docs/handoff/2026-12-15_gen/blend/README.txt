Day blend for generator keyframes/plates (sets thread, Dec 15): motion day tail + all set passes (rickfinish day, harbourlift, storyprop/fgdress/propclear S04+S11) + faces ygfz4h bbd03a69 + posekey + heldprop + facelock (7vfm7p) + kfpath S11 (alpiq3 16108ef).
2K locked-camera run on the PC (needs mvp-media yzrarr >= 9cff94ac sets-kit/keyframes.py, genclean.py, kfframe.py, post2d.py):
  blender -b day_S04S11_..._kfpath.blend -P sets-kit/keyframes.py -- OUT=lock2k/S11 KFFRAMES=kfl.json KFCLIPS=kfc.json SHOTS=S11 KFSTILLS=0 KFLOCK=1 KFFIX=0 KFW=1440 KFH=2560
  (S06 dive: KFFRAMES=kfl06.json KFCLIPS=kfc06.json SHOTS=S06). Set cycles device GPU in the user prefs or add --cycles-device OPTIX after the -- args are not read by Blender; use: blender -b X -P keyframes.py --cycles-device OPTIX -- ...
Delete this blend from project files once copied (storage).
