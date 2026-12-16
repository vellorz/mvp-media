@echo off
rem rvk7r = REST shots of the FULL Reykjavik video (owner Dec 16 01:26Z: full posting-ready ~60 s, Blender, for Thursday).
rem Runs on the rvk7n_*.blend that chain_rvk7n (v10) built: the v10 pass stack already covers ALL shots; v10 rendered only S04-S12.
rem Blend per shot (sets thread SETS_REST.md, yzrarr 248adb65): day S02 S17 / interior S03 S15 S16 S19 S21 S23 S24 / nightx S20 S25 S26 S27
rem nightx = 4th blend: rvk7n_night + rickfinish MODE=night GLOWMIX=-0.35 + nightext (S12 keeps rvk7n_night).
rem Per-shot clipgate (blocking per shot: a failing shot is NOT rendered, the others are). Writes only under D:\AI\MVP-render\rvk7. Launch via WMI.
set JOB=rvk7r
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set R=D:\AI\MVP-render\rvk3
set W=D:\AI\MVP-render\rvk7
set S=%W%\wt\render-test\rvk7
set LOG=%W%\chain_7r.log
set FAST=1
set PCT=100
set SPP=16
set DAYSH=S02 S06 S07 S11 S17
set INTSH=S03 S10 S15 S16 S19 S21 S23 S24
set NXSH=S20 S25 S26 S27
set FACESHA=34228681
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
:wait
findstr /c:"rvk7n done" /c:"CLIPGATE_BLOCKED" D:\AI\MVP-render\GPU_FREE_rvk7n.txt > nul 2> nul || (timeout /t 60 /nobreak > nul & goto wait)
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
for /f %%g in ('powershell -NoProfile -Command "[math]::Floor((Get-PSDrive D).Free/1GB)"') do set FREEGB=%%g
echo %date% %time% D_FREE_GB %FREEGB% >> %LOG%
if %FREEGB% lss 210 (echo DISK_GUARD_STOP >> %LOG% & echo DISK_GUARD_STOP > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 1)
cd /d %W%\wt
"%G%" pull --rebase origin claude/project-thread-5kt6vs >> %LOG% 2>&1
echo %date% %time% WT_HEAD >> %LOG%
"%G%" log -1 --format=%%h >> %LOG% 2>&1
cd /d %W%
set D=%W%\rvk7n_day.blend
set I=%W%\rvk7n_interior.blend
set N=%W%\rvk7n_night.blend
set X=%W%\rvk7n_nightx.blend
if exist %W%\rest_prep.ok goto gate
rem ---- keep the v10 blends: rest passes write to copies (pilot re-renders stay possible from rvk7n_*) ----
copy /y %D% %W%\rvk7r_day.blend >> %LOG% 2>&1
copy /y %I% %W%\rvk7r_interior.blend >> %LOG% 2>&1
set D=%W%\rvk7r_day.blend
set I=%W%\rvk7r_interior.blend
rem ---- 4th blend: night exteriors (sets yzrarr 248adb65) ----
"%B%" -b %N% -P %S%\rickfinish_post.py -- MODE=night GLOWMIX=-0.35 SAVE=%X% >> %LOG% 2>&1
rem nightxcomp: rickfinish re-run after nofs cut the image feed of inksh_mix (white frames, cloud Dec 16)
"%B%" -b %X% -P %S%\nightxcomp.py >> %LOG% 2>&1
"%B%" -b %X% -P %S%\nightext.py -- SAVE=%X% >> %LOG% 2>&1
rem day street S02/S17: hex ground -> stone (sets optional line)
"%B%" -b %D% -P %S%\nightext.py -- NXSHOTS=S02,S17 NXMATTE=0 NXQC1=.46,.43,.39 NXQC2=.36,.34,.31 NXFLOOROBJ= SAVE=%D% >> %LOG% 2>&1
rem ---- faces: Rick flat hair + new kinds + kid sizing (faces ygfz4h restcards; c16r archive below) ----
if exist %W%\c16r\restcards_3422.ok goto c16rok
if not exist %W%\c16r mkdir %W%\c16r
cd /d %W%\wt
"%G%" fetch origin claude/project-thread-ygfz4h >> %LOG% 2>&1
"%G%" archive --format=tar -o %W%\c16r.tar %FACESHA% costumes16 render-test/rvk3/bodycards16b render-test/rvk3/face2cards render-test/rvk3/look16 gap-audit/kit/face2 >> %LOG% 2>&1
cd /d %W%\c16r
tar -xf %W%\c16r.tar >> %LOG% 2>&1
del %W%\c16r.tar
echo ok> %W%\c16r\restcards_3422.ok
:c16rok
cd /d %W%
set FACEDIR=%W%\c16r\render-test\rvk3\face2cards
set LOOKDIR=%W%\c16r\render-test\rvk3\look16
set BODYDIR=%W%\c16r\render-test\rvk3\bodycards16b
set C16=%W%\c16r
set CASTJSON=%S%\cast.json
rem CASTJSON cleared: restcards uses its own restcards_kinds.json (render-test/rvk7/cast.json made it find 0 kids, cloud run Dec 16)
set CASTJSON=
for %%f in (%D% %I% %X%) do "%B%" -b %%f -P %W%\c16r\gap-audit\kit\face2\restcards.py -- %%f >> %LOG% 2>&1
set CASTJSON=%S%\cast.json
rem ---- REST DROP-INS (motion / camera / QA threads) ----
rem REST_DROPINS
rem ---- motion thread 7vfm7p ebc80f39 restmotion.sh v2 (vendored; leanguard also fixes pilot S07/S10 lean -> re-rendered): readers hold real open books, story beats hold-and-snap, capture QA fixes ----
for %%f in (%D% %I% %X%) do call :restmotion %%f
rem ---- faces headseat v2 FIX (ygfz4h 34228681 v2.1: worst-frame seat, arm roots onto torso, raised arms off faces): re-aspect kid split cards, seat heads + arm roots on the body (S11_boy floated +.25 HW in v10 -> S11 re-rendered here) ----
set HS_SHOTS=S02,S06,S07,S11,S17
"%B%" -b %D% -P %W%\c16r\gap-audit\kit\face2\headseat.py -- %D% FIX >> %LOG% 2>&1
set HS_SHOTS=S03,S10,S15,S16,S19,S21,S23,S24
"%B%" -b %I% -P %W%\c16r\gap-audit\kit\face2\headseat.py -- %I% FIX >> %LOG% 2>&1
set HS_SHOTS=S20,S25,S26,S27
"%B%" -b %X% -P %W%\c16r\gap-audit\kit\face2\headseat.py -- %X% FIX >> %LOG% 2>&1
set HS_SHOTS=
rem ---- sets yzrarr d92088b9 restage: S02 bookseller -0.45 m screen-left so the pair centres (camera FRAME_PAIR .60) ----
"%B%" -b %D% -P %S%\restage.py -- SAVE=%D% >> %LOG% 2>&1
rem REST_DROPINS_CAMERA
rem ---- camera thread alpiq3 5212c5e (vendored): camrick v16.3 on the rest shots only, dives land 16 f before the cut, pair framing, S03 keep-in-view ----
set DIVEHOLD=0
set KEEP=
set KICKS=S11:746
set SHOTS=S02,S17
"%B%" -b %D% -P %S%\camrick163.py -- %D% >> %LOG% 2>&1
set SHOTS=S03,S15,S16,S19,S21,S23,S24
"%B%" -b %I% -P %S%\camrick163.py -- %I% >> %LOG% 2>&1
set SHOTS=S20,S25,S26,S27
"%B%" -b %X% -P %S%\camrick163.py -- %X% >> %LOG% 2>&1
set SHOTS=
set DIVEHOLD=
for %%f in (%D% %I% %X%) do "%B%" -b %%f -P %S%\cam2\divehold.py -- %%f >> %LOG% 2>&1
"%B%" -b %D% -P %S%\cam2\pairfix.py -- %D% S02 >> %LOG% 2>&1
"%B%" -b %I% -P %S%\cam2\pairfix.py -- %I% S15 >> %LOG% 2>&1
"%B%" -b %X% -P %S%\cam2\pairfix.py -- %X% S26 >> %LOG% 2>&1
"%B%" -b %I% -P %S%\cam2\keepwin.py -- %I% "S03:140-156:bookseller+shopkeeper" >> %LOG% 2>&1
rem armclear (motion 7vfm7p) limited to the shots rendered from each copy: v10 ran it over ALL 1786 frames per blend (~1 h+ each) and the PC
rem killed those runs Dec 16 ~22:05 CT, so the pilot S11 grandma/mailbox fix lands here (S11 re-rendered); after camera passes (rays use the final cameras)
set SHOTS=S02,S06,S07,S11,S17
"%B%" -b %D% -P %S%\armclear.py -- %D% >> %LOG% 2>&1
set SHOTS=S03,S10,S15,S16,S19,S21,S23,S24
"%B%" -b %I% -P %S%\armclear.py -- %I% >> %LOG% 2>&1
set SHOTS=S20,S25,S26,S27
"%B%" -b %X% -P %S%\armclear.py -- %X% >> %LOG% 2>&1
set SHOTS=
rem csoff again after restcards/heldprop (capture final gate SHADOWCARD; idempotent)
for %%f in (%D% %I% %X%) do "%B%" -b %%f -P %S%\csoff.py -- %%f >> %LOG% 2>&1
echo ok> %W%\rest_prep.ok
:gate
set INKSHDIR=%W%\c16n\gap-audit\kit\face2\ink
set INKSH_AUTO=1
"%B%" -b %X% -P %S%\nofs.py >> %LOG% 2>&1
set INKSH_AUTO=
set D=%W%\rvk7r_day.blend
set I=%W%\rvk7r_interior.blend
set OKD=
set OKI=
set OKX=
rem FX props move by themselves (motion thread: S24 H_jdrop pages, S20 W_barw barrier weights): GRIP-exempt like mechanisms
set MECH=platen^|lever^|crane^|clock^|hourhand^|minutehand^|pendulum^|door^|wheel^|gear^|crank^|jdrop^|barw
for %%s in (%DAYSH%) do (set HS_SHOTS=%%s& "%B%" -b %D% -P %W%\c16r\gap-audit\kit\face2\headseat.py >> %LOG% 2>&1 && "%B%" -b %D% -P %S%\clipgate.py -- %W%\gate_7r_%%s.json %%s >> %LOG% 2>&1 && call set OKD=%%OKD%% %%s || echo %date% %time% GATE_BLOCKED_SHOT %%s headseat-or-clipgate >> %LOG%)
for %%s in (%INTSH%) do (set HS_SHOTS=%%s& "%B%" -b %I% -P %W%\c16r\gap-audit\kit\face2\headseat.py >> %LOG% 2>&1 && "%B%" -b %I% -P %S%\clipgate.py -- %W%\gate_7r_%%s.json %%s >> %LOG% 2>&1 && call set OKI=%%OKI%% %%s || echo %date% %time% GATE_BLOCKED_SHOT %%s headseat-or-clipgate >> %LOG%)
for %%s in (%NXSH%) do (set HS_SHOTS=%%s& "%B%" -b %X% -P %W%\c16r\gap-audit\kit\face2\headseat.py >> %LOG% 2>&1 && "%B%" -b %X% -P %S%\clipgate.py -- %W%\gate_7r_%%s.json %%s >> %LOG% 2>&1 && call set OKX=%%OKX%% %%s || echo %date% %time% GATE_BLOCKED_SHOT %%s headseat-or-clipgate >> %LOG%)
set HS_SHOTS=
set MECH=
set GATE=warn
"%B%" -b %D% -P %S%\limbread.py -- %W%\limb_7r_day.json >> %LOG% 2>&1
"%B%" -b %I% -P %S%\limbread.py -- %W%\limb_7r_interior.json >> %LOG% 2>&1
"%B%" -b %X% -P %S%\limbread.py -- %W%\limb_7r_nightx.json >> %LOG% 2>&1
set GATE=
echo %date% %time% GATE_PASS_SHOTS day[%OKD%] interior[%OKI%] nightx[%OKX%] >> %LOG%
echo %date% %time% RENDER_START >> %LOG%
if not "%OKD%"=="" "%B%" -b %D% --threads 8 --python %R%\pcrender.py -- %W%\frames_7r %OKD% >> %W%\render_7r.log 2>&1
if not "%OKI%"=="" "%B%" -b %I% --threads 8 --python %R%\pcrender.py -- %W%\frames_7r %OKI% >> %W%\render_7r.log 2>&1
if not "%OKX%"=="" "%B%" -b %X% --threads 8 --python %R%\pcrender.py -- %W%\frames_7r %OKX% >> %W%\render_7r.log 2>&1
echo %date% %time% RENDER_END >> %LOG%
"%B%" -b --python %R%\pcencode.py -- %W%\frames_7r %W%\clips_7r >> %LOG% 2>&1
echo %date% %time% ENCODE_END >> %LOG%
set O=%W%\wt\render-test\rvk7\prev_7r
if not exist %O% mkdir %O%
copy /y %W%\clips_7r\*.mp4 %O%\ >> %LOG% 2>&1
copy /y %W%\gate_7r_*.json %O%\ >> %LOG% 2>&1
copy /y %W%\limb_7r_*.json %O%\ >> %LOG% 2>&1
powershell -NoProfile -Command "Get-Content %W%\render_7r.log -Tail 200 | Set-Content %O%\render_7r_tail.log; Get-Content %LOG% | Set-Content %O%\chain_7r.log" >> %LOG% 2>&1
echo %date% %time% %JOB% done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
cd /d %W%\wt
"%G%" add render-test/rvk7/prev_7r >> %LOG% 2>&1
"%G%" commit -m "rvk7r: full-video REST clips (S02 S03 S15-S17 S19-S21 S23-S27)" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-5kt6vs >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-5kt6vs >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
for /f %%c in ('"%G%" rev-parse --short HEAD') do set C=%%c
echo %date% %time% CHAIN_DONE %C% >> %LOG%
goto :eof
:restmotion
rem motion thread 7vfm7p ebc80f39 restmotion.sh v2 (vendored, same order): leanguard default, S21 stamp propsnap, held books, CALM+beats+NOD, S03 shopkeeper 1-f snap
"%B%" -b %1 -P %S%\leanguard.py -- %1 >> %LOG% 2>&1
set "PROPSNAP=O_stamp|1384:1000.35,0.9,0.676|1387:999.85,1.0,0.84|1391:999.85,1.0,0.84|1393:999.85,1.0,0.772|1396:999.85,1.0,0.772|1398:999.85,1.0,0.84|1414:999.85,1.0,0.84|1418:1000.55,1.4,1.11|1423:1000.55,1.4,1.11|1425:1000.55,1.4,1.036|1428:1000.55,1.4,1.036|1430:1000.55,1.4,1.11|1437:1000.55,1.4,1.11|1441:1000.35,0.9,1.11|1444:1000.35,0.9,0.676"
"%B%" -b %1 -P %S%\propsnap.py -- %1 >> %LOG% 2>&1
set PROPSNAP=
set HELD=S17_boy:held_book_open:-1:readbook,S17_fisherman:held_book_open:1:readbook,S17_girl:held_book_open:1:readbook,S23_apprentice:held_book_open:-1:readbook,S26_girl:held_book_open:-1:readbook,S27_fisherman:held_book_open:-1:readbook
set ARM=read
set HOLD=0
"%B%" -b %1 -P %S%\heldprop.py -- %S%\restspans.json %S%\assets\held_book_open\held_book_open.blend %1 >> %LOG% 2>&1
set HELD=
set ARM=
set HOLD=
set CALM=S03_bookseller:125-183,S03_shopkeeper:125-183,S15_girl:940-1005,S15_kid:940-1005,S15_teen:940-1005,S16_bookseller:1005-1045,S17_fisherman:1105-1135,S20_customs:1305-1340,S24_kid:1510-1561,S17_boy:1130-1150,S17_girl:1130-1160,S17_c2:1095-1140,S02_girl:4-124,S26_kid:1604-1668
set BEATS=S02_bookseller:34-70:-:palm_up,S03_bookseller:134-165:hip:palm_up,S15_kid:948-970:tada:tada,S15_girl:950-972:tada:tada,S15_teen:952-972:palm_up:tada,S15_kid:978-1005:chest:chest,S15_girl:980-1005:clasp:clasp,S15_teen:983-1005:chest:hip,S17_c2:1105-1130:clasp:clasp,S19_bookseller:1176-1200:-:point,S19_bookseller:1225-1255:clasp:clasp,S20_customs:1313-1335:out_hip:hip,S21_customs:1360-1378:-:point,S21_customs:1385-1444:hip:grab=O_stamp,S23_printer:1472-1505:tada:tada,S24_kid:1544-1560:tada:tada,S26_grandma:1646-1668:tada:tada,S26_kid:1648-1670:tada:palm_up
set NOD=S27_fisherman:1670-1786:14:4,S02_kid:10-124:16:4
set SNAP=3
"%B%" -b %1 -P %S%\beatpose.py -- %1 >> %LOG% 2>&1
set CALM=
set NOD=
set BEATS=S03_shopkeeper:146-182:-:tada
set SNAP=1
"%B%" -b %1 -P %S%\beatpose.py -- %1 >> %LOG% 2>&1
set BEATS=
set SNAP=
goto :eof
