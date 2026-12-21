# S06 gates

Overall: FAIL

| Gate | Owner | Verdict | rc | Seconds | Summary | Log |
|---|---|---|---|---|---|---|
| motionprobe | M | PASS | -11 | 3.558 | MOTIONPROBE_OK /home/user/mt/gates1/S06_53743c89255b44549f81d881ef8d1961/motionprobe.json 2 | [log](S06_53743c89255b44549f81d881ef8d1961/motionprobe.log) |
| blcollide | M | PASS | -11 | 4.926 | CONTACTS_OK 204 frames | [log](S06_53743c89255b44549f81d881ef8d1961/blcollide.log) |
| walkphase | M | FAIL | 1 | 0.026 | WALKPHASE FAIL 0/1 walks pass | [log](S06_53743c89255b44549f81d881ef8d1961/walkphase.log) |
| bodymotion | M | PASS | 0 | 0.037 | REPEATCHECK OK 0 repeated beat pairs | [log](S06_53743c89255b44549f81d881ef8d1961/bodymotion.log) |
| handprop | M | FAIL | 1 | 0.043 | HANDPROP FAIL {'POP': 2, 'SNAPRATE': 1} | [log](S06_53743c89255b44549f81d881ef8d1961/handprop.log) |
| contactevents | M | PASS | 0 | 0.034 | CONTACTEVENTS 1 {'step': 1} -> /home/user/mt/gates1/S06_53743c89255b44549f81d881ef8d1961/contactevents.json | [log](S06_53743c89255b44549f81d881ef8d1961/contactevents.log) |
| shouldergap | M | PASS | -11 | 4.1 | SHOULDERGAP OK 4/4 arm tracks attached in every frame \| faults {} | [log](S06_53743c89255b44549f81d881ef8d1961/shouldergap.log) |
| turnsync | C | PASS | -11 | 1.116 | TURNSYNC PASS frames 337 fail 0 | [log](S06_53743c89255b44549f81d881ef8d1961/turnsync.log) |
| facealive | C | PASS | -11 | 1.294 | FACEALIVE PASS MAXRUN 24 | [log](S06_53743c89255b44549f81d881ef8d1961/facealive.log) |
| headgap | C | PASS | -11 | 48.54 | headgap PASS 403 char-frames, worst {'monk': (532, np.float64(-0.116)), 'shopman': (540, np.float64(-0.099))} fails 0 | [log](S06_53743c89255b44549f81d881ef8d1961/headgap.log) |
| camfollow_check | K | PASS | -11 | 6.748 | camfollow_check: PASS | [log](S06_53743c89255b44549f81d881ef8d1961/camfollow_check.log) |
