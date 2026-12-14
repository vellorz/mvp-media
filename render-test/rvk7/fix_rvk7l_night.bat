@echo off
rem fix_rvk7l_night.bat (run 2, Dec 14: + actpass 80f4e98 lap pose + seatlegs v3b d9311c7): v8 night rebuild with actpass read v3 (7vfm7p 07eadc7 via 5kt6vs 200cd8a4) after chain_rvk7l2 ran the old read (gate GRIP S12). Waits: runs if chain_rvk7l2 writes CLIPGATE_BLOCKED, exits if it writes rvk7l done (launch only while GPU_FREE_rvk7l.txt does not exist). Rebuilds rvk7l_night from rvk7_night with the exact l2 night pass list, then nofs+headpass fit on night only (day/interior already have them), gate on all 3, render/encode/push as chain_rvk7l2 :render. Launch via WMI.
set JOB=rvk7l
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set R=D:\AI\MVP-render\rvk3
set W=D:\AI\MVP-render\rvk7
set S=%W%\wt\render-test\rvk7
set LOG=%W%\chain_7l.log
set FAST=1
set PCT=100
set SPP=16
cd /d %W%
echo %date% %time% FIXN_WAIT >> %LOG%
:wait
findstr /c:"rvk7l done" D:\AI\MVP-render\GPU_FREE_rvk7l.txt > nul 2> nul && (echo %date% %time% FIXN_SKIP chain rendered >> %LOG% & exit /b 0)
findstr /c:"CLIPGATE_BLOCKED" D:\AI\MVP-render\GPU_FREE_rvk7l.txt > nul 2> nul || (timeout /t 60 /nobreak > nul & goto wait)
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
echo %date% %time% FIXN_START >> %LOG%
set FACEDIR=%W%\c16\render-test\rvk3\face2cards
set BODYDIR=%W%\c16k\render-test\rvk3\bodycards16b
set BEAN16=1
set KIDS=S11_boy
set C16=%W%\c16k
set C16HATS=%W%\c16\costumes16\hats
set CASTJSON=%S%\cast.json
set N=%W%\rvk7l_nightfix.blend
"%B%" -b %W%\rvk7_night.blend -P %S%\rvk7faces.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\beanpass.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\csoff.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\propsettle.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\sitfix.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\s12fix.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\s12calm.py -- %N% >> %LOG% 2>&1
set SITDIR=%BODYDIR%
"%B%" -b %N% -P %S%\seatlegs.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\feetlock.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\walkcad.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\posepass.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\insertfix.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\hatsleak.py -- %N% >> %LOG% 2>&1
set KRANGE=177-893
set KICKS=S11:746,S07:452
"%B%" -b %N% -P %S%\camkick.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\camrick6.py -- %N% >> %LOG% 2>&1
set ACTS=S12_dad:read:789-834:N_journal
"%B%" -b %N% -P %S%\actpass.py -- %N% >> %LOG% 2>&1
set ACTS=
"%B%" -b %N% -P %S%\listenpass.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\pairturn.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\eyeline.py -- apply %N% %S%\look >> %LOG% 2>&1
"%B%" -b %N% -P %S%\walkbob.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\walkarms.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\handsmooth.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\headpass.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\idlefloor.py -- %N% >> %LOG% 2>&1
set PLANKC1=.20,.10,.04
set PLANKC2=.15,.075,.03
"%B%" -b %N% -P %S%\rickfinish_post.py -- MODE=interior SAVE=%N% >> %LOG% 2>&1
if not exist %N% (echo %date% %time% FIXN_FAILED no blend >> %LOG% & exit /b 4)
"%B%" -b %N% -P %S%\nofs.py >> %LOG% 2>&1
set HP_MODE=fit
"%B%" -b %N% -P %S%\headpass.py -- %N% >> %LOG% 2>&1
set HP_MODE=
if exist %W%\rvk7l_night.blend ren %W%\rvk7l_night.blend rvk7l_night_readv1.blend.partial
ren %N% rvk7l_night.blend
set GATEFAIL=0
"%B%" -b %W%\rvk7l_day.blend -P %S%\clipgate.py -- %W%\gate_7l_day.json S04 S06 S07 S08 S11 >> %LOG% 2>&1 || set GATEFAIL=1
"%B%" -b %W%\rvk7l_interior.blend -P %S%\clipgate.py -- %W%\gate_7l_interior.json S09 S10 >> %LOG% 2>&1 || set GATEFAIL=1
"%B%" -b %W%\rvk7l_night.blend -P %S%\clipgate.py -- %W%\gate_7l_night.json S12 >> %LOG% 2>&1 || set GATEFAIL=1
if "%GATEFAIL%"=="1" (echo %date% %time% CLIPGATE_BLOCKED >> %LOG% & echo CLIPGATE_BLOCKED > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 3)
echo %date% %time% RENDER_START >> %LOG%
"%B%" -b %W%\rvk7l_day.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7l S04 S06 S07 S08 S11 >> %W%\render_7l.log 2>&1
"%B%" -b %W%\rvk7l_interior.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7l S09 S10 >> %W%\render_7l.log 2>&1
"%B%" -b %W%\rvk7l_night.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7l S12 >> %W%\render_7l.log 2>&1
echo %date% %time% RENDER_END >> %LOG%
"%B%" -b --python %R%\pcencode.py -- %W%\frames_7l %W%\clips_7l >> %LOG% 2>&1
echo %date% %time% ENCODE_END >> %LOG%
set O=%W%\wt\render-test\rvk7\prev_7l
if not exist %O% mkdir %O%
copy /y %W%\clips_7l\*.mp4 %O%\ >> %LOG% 2>&1
powershell -NoProfile -Command "Get-Content %W%\render_7l.log -Tail 200 | Set-Content %O%\render_7l_tail.log; Get-Content %LOG% | Set-Content %O%\chain_7l.log" >> %LOG% 2>&1
echo %date% %time% %JOB% done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
cd /d %W%\wt
"%G%" add render-test/rvk7/prev_7l >> %LOG% 2>&1
"%G%" commit -m "rvk7l: pilot v8 clips S04-S12 (feetlock, S06 pairstage)" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-5kt6vs >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-5kt6vs >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
rmdir /s /q %W%\frames_7l
for /f %%c in ('"%G%" rev-parse --short HEAD') do set C=%%c
echo %date% %time% CHAIN_DONE %C% >> %LOG%

