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
set DAYSH=S02 S17
set INTSH=S03 S15 S16 S19 S21 S23 S24
set NXSH=S20 S25 S26 S27
set FACESHA=de8b3458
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
"%B%" -b %X% -P %S%\nightext.py -- SAVE=%X% >> %LOG% 2>&1
rem day street S02/S17: hex ground -> stone (sets optional line)
"%B%" -b %D% -P %S%\nightext.py -- NXSHOTS=S02,S17 NXMATTE=0 NXQC1=.46,.43,.39 NXQC2=.36,.34,.31 NXFLOOROBJ= SAVE=%D% >> %LOG% 2>&1
rem ---- faces: Rick flat hair + new kinds + kid sizing (faces ygfz4h restcards; c16r archive below) ----
if exist %W%\c16r\restcards_de8b.ok goto c16rok
if not exist %W%\c16r mkdir %W%\c16r
cd /d %W%\wt
"%G%" fetch origin claude/project-thread-ygfz4h >> %LOG% 2>&1
"%G%" archive --format=tar -o %W%\c16r.tar %FACESHA% costumes16 render-test/rvk3/bodycards16b render-test/rvk3/face2cards render-test/rvk3/look16 gap-audit/kit/face2 >> %LOG% 2>&1
cd /d %W%\c16r
tar -xf %W%\c16r.tar >> %LOG% 2>&1
del %W%\c16r.tar
echo ok> %W%\c16r\restcards_de8b.ok
:c16rok
cd /d %W%
set FACEDIR=%W%\c16r\render-test\rvk3\face2cards
set LOOKDIR=%W%\c16r\render-test\rvk3\look16
set BODYDIR=%W%\c16r\render-test\rvk3\bodycards16b
set C16=%W%\c16r
set CASTJSON=%S%\cast.json
for %%f in (%D% %I% %X%) do "%B%" -b %%f -P %W%\c16r\gap-audit\kit\face2\restcards.py -- %%f >> %LOG% 2>&1
rem ---- REST DROP-INS (motion / camera / QA threads) ----
rem REST_DROPINS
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
for %%s in (%DAYSH%) do (set HS_SHOTS=%%s& "%B%" -b %D% -P %W%\c16r\gap-audit\kit\face2\headseat.py >> %LOG% 2>&1 && "%B%" -b %D% -P %S%\clipgate.py -- %W%\gate_7r_%%s.json %%s >> %LOG% 2>&1 && call set OKD=%%OKD%% %%s || echo %date% %time% GATE_BLOCKED_SHOT %%s headseat-or-clipgate >> %LOG%)
for %%s in (%INTSH%) do (set HS_SHOTS=%%s& "%B%" -b %I% -P %W%\c16r\gap-audit\kit\face2\headseat.py >> %LOG% 2>&1 && "%B%" -b %I% -P %S%\clipgate.py -- %W%\gate_7r_%%s.json %%s >> %LOG% 2>&1 && call set OKI=%%OKI%% %%s || echo %date% %time% GATE_BLOCKED_SHOT %%s headseat-or-clipgate >> %LOG%)
for %%s in (%NXSH%) do (set HS_SHOTS=%%s& "%B%" -b %X% -P %W%\c16r\gap-audit\kit\face2\headseat.py >> %LOG% 2>&1 && "%B%" -b %X% -P %S%\clipgate.py -- %W%\gate_7r_%%s.json %%s >> %LOG% 2>&1 && call set OKX=%%OKX%% %%s || echo %date% %time% GATE_BLOCKED_SHOT %%s headseat-or-clipgate >> %LOG%)
set HS_SHOTS=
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
