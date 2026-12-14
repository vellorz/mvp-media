@echo off
rem rvk7m pilot v9 (Dec 14) = v8 (chain_rvk7l2 + night run 2) + V9_QUEUE.md: bean v3 bodycards (rule 691a, ygfz4h aa395a95 extraction c16m incl. btopqL/qR/back, HATFLAT + bowler v4 hats, mitt16, skinpass E .93, bodypass 1.1 + MIRFIX, inkshadow v4.1 in nofs, headpass cap .08), motion 7vfm7p bcc9eae (turnpass, gestphrase, propkeep, throwfix, walkbob footfalls, camkick newest-five cap, insertfix f/16 + no motion blur, posepass), camrick v13 (alpiq3 fd9712a), clipgate + framecheck (alpiq3 c320d1d). Waits for rvk7l done.
rem Waits for GPU_FREE_rvk7p. Writes only under D:\AI\MVP-render\rvk7. Launch via WMI.
set JOB=rvk7m
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set R=D:\AI\MVP-render\rvk3
set W=D:\AI\MVP-render\rvk7
set S=%W%\wt\render-test\rvk7
set LOG=%W%\chain_7m.log
set FAST=1
set PCT=100
set SPP=16
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
:wait
findstr /c:"rvk7l done" D:\AI\MVP-render\GPU_FREE_rvk7l.txt > nul 2> nul || (timeout /t 60 /nobreak > nul & goto wait)
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
for /f %%g in ('powershell -NoProfile -Command "[math]::Floor((Get-PSDrive D).Free/1GB)"') do set FREEGB=%%g
echo %date% %time% D_FREE_GB %FREEGB% >> %LOG%
if %FREEGB% lss 210 (echo DISK_GUARD_STOP >> %LOG% & echo DISK_GUARD_STOP > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 1)
if exist %W%\rvk7m_night.blend goto render
cd /d %W%\wt
"%G%" fetch origin claude/project-thread-ygfz4h >> %LOG% 2>&1
"%G%" fetch origin claude/project-thread-ygfz4h aa395a95 >> %LOG% 2>&1
if exist %W%\c16\costumes16 goto c16ok
if not exist %W%\c16 mkdir %W%\c16
"%G%" archive --format=tar -o %W%\c16.tar ac5add2 costumes16 render-test/rvk3/face2cards render-test/rvk3/bodycards16 >> %LOG% 2>&1
cd /d %W%\c16
tar -xf %W%\c16.tar >> %LOG% 2>&1
del %W%\c16.tar
:c16ok
if exist %W%\c16k\costumes16 goto c16kok
if not exist %W%\c16k mkdir %W%\c16k
cd /d %W%\wt
"%G%" archive --format=tar -o %W%\c16k.tar 908b0bbd costumes16 render-test/rvk3/bodycards16b >> %LOG% 2>&1
cd /d %W%\c16k
tar -xf %W%\c16k.tar >> %LOG% 2>&1
del %W%\c16k.tar
:c16kok
if exist %W%\c16m\costumes16 goto c16mok
if not exist %W%\c16m mkdir %W%\c16m
cd /d %W%\wt
"%G%" archive --format=tar -o %W%\c16m.tar aa395a95 costumes16 render-test/rvk3/bodycards16b gap-audit/kit/face2/skin gap-audit/kit/face2/ink >> %LOG% 2>&1
cd /d %W%\c16m
tar -xf %W%\c16m.tar >> %LOG% 2>&1
del %W%\c16m.tar
:c16mok
cd /d %W%
set FACEDIR=%W%\c16\render-test\rvk3\face2cards
set BODYDIR=%W%\c16m\render-test\rvk3\bodycards16b
set BEAN16=1
set KIDS=S11_boy
set C16=%W%\c16m
set C16HATS=%W%\c16m\costumes16\hats
set CASTJSON=%S%\cast.json
for %%m in (day interior night) do "%B%" -b %W%\rvk7_%%m.blend -P %S%\rvk7faces.py -- %W%\rvk7m_%%m.blend >> %LOG% 2>&1
for %%m in (day interior night) do "%B%" -b %W%\rvk7m_%%m.blend -P %S%\beanpass.py -- %W%\rvk7m_%%m.blend >> %LOG% 2>&1
for %%m in (day interior night) do "%B%" -b %W%\rvk7m_%%m.blend -P %S%\csoff.py -- %W%\rvk7m_%%m.blend >> %LOG% 2>&1
for %%m in (day interior night) do "%B%" -b %W%\rvk7m_%%m.blend -P %S%\propsettle.py -- %W%\rvk7m_%%m.blend >> %LOG% 2>&1
set N=%W%\rvk7m_night.blend
set I=%W%\rvk7m_interior.blend
set D=%W%\rvk7m_day.blend
"%B%" -b %N% -P %S%\sitfix.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\s12fix.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\s12calm.py -- %N% >> %LOG% 2>&1
set SITDIR=%BODYDIR%
"%B%" -b %N% -P %S%\seatlegs.py -- %N% >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\feetlock.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\walkcad.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\posepass.py -- %%f >> %LOG% 2>&1
"%B%" -b %D% -P %S%\tests\pairstage.py -- %D% S06 S06_bookseller S06_fishwife 320 >> %LOG% 2>&1
"%B%" -b %I% -P %S%\leverfix.py -- %I% >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\insertfix.py -- %%f >> %LOG% 2>&1
"%B%" -b %I% -P %S%\pressinsert.py -- %I% >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\hatsleak.py -- %%f >> %LOG% 2>&1
set KRANGE=177-893
set KICKS=S11:746,S07:452
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\camkick.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\camrick6.py -- %%f >> %LOG% 2>&1
set ACTS=S12_dad:read:771-834:N_journal
set READWITH=S12_circ0,S12_circ1
"%B%" -b %N% -P %S%\actpass.py -- %N% >> %LOG% 2>&1
set ACTS=
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\listenpass.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\pairturn.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\reactpass.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\eyeline.py -- apply %%f %S%\look >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\turnpass.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\walkbob.py -- %%f >> %LOG% 2>&1
"%B%" -b %D% -P %S%\gestsnap.py -- %D% >> %LOG% 2>&1
"%B%" -b %D% -P %S%\gesthold.py -- %D% >> %LOG% 2>&1
for %%f in (%D% %I%) do "%B%" -b %%f -P %S%\gestphrase.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I%) do "%B%" -b %%f -P %S%\propkeep.py -- %%f >> %LOG% 2>&1
set ACTS=S12_dad:read:771-834:N_journal
"%B%" -b %N% -P %S%\gestphrase.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\propkeep.py -- %N% >> %LOG% 2>&1
set ACTS=
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\throwfix.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\elbowpass.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\walkarms.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\handsmooth.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\headpass.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\idlefloor.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %C16%\costumes16\arms\mitt16.py -- %%f >> %LOG% 2>&1
"%B%" -b %D% -P %S%\rickfinish_post.py -- MODE=day SAVE=%D% >> %LOG% 2>&1
set PLANKC1=.20,.10,.04
set PLANKC2=.15,.075,.03
"%B%" -b %I% -P %S%\rickfinish_post.py -- MODE=interior SAVE=%I% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\rickfinish_post.py -- MODE=interior SAVE=%N% >> %LOG% 2>&1
rem sets yzrarr fc5352b: lettered near-foreground story prop per shot + practicals out of camera-to-character lines (S12 lamp/book)
"%B%" -b %D% -P %S%\storyprop.py -- MODE=day SAVE=%D% >> %LOG% 2>&1
"%B%" -b %I% -P %S%\storyprop.py -- MODE=interior SAVE=%I% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\storyprop.py -- MODE=night SAVE=%N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\propclear.py -- SAVE=%N% SHOTS=S12 >> %LOG% 2>&1
set SK_E=.95
rem PC calibration (faces thread: PC heads clip ~+8 luma vs cloud stills): sk_e.txt one line overrides SK_E
if exist %W%\sk_e.txt set /p SK_E=<%W%\sk_e.txt
echo %date% %time% SK_E=%SK_E% >> %LOG%
set SK_B=.06
set SK_G=.12
set SIDES=S04:1,S06:1,S07:1,S08:1,S09:1,S10:1,S11:1,S12:1
set TINTS=S12:1.0,.93,.85
set BP_E=1.1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %C16%\gap-audit\kit\face2\skin\skinpass.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %C16%\costumes16\shade\bodypass.py -- %%f >> %LOG% 2>&1
:render
set INKSHDIR=%W%\c16m\gap-audit\kit\face2\ink
for %%m in (day interior night) do "%B%" -b %W%\rvk7m_%%m.blend -P %S%\nofs.py >> %LOG% 2>&1
set HP_MODE=fit
for %%m in (day interior night) do "%B%" -b %W%\rvk7m_%%m.blend -P %S%\headpass.py -- %W%\rvk7m_%%m.blend >> %LOG% 2>&1
set HP_MODE=
set GATEFAIL=0
"%B%" -b %W%\rvk7m_day.blend -P %S%\clipgate.py -- %W%\gate_7m_day.json S04 S06 S07 S08 S11 >> %LOG% 2>&1 || set GATEFAIL=1
"%B%" -b %W%\rvk7m_interior.blend -P %S%\clipgate.py -- %W%\gate_7m_interior.json S09 S10 >> %LOG% 2>&1 || set GATEFAIL=1
"%B%" -b %W%\rvk7m_night.blend -P %S%\clipgate.py -- %W%\gate_7m_night.json S12 >> %LOG% 2>&1 || set GATEFAIL=1
rem limbread (motion 7vfm7p 92466204, Codex T095 #8): WARN only in v9, results pushed with the clips
for %%m in (day interior night) do "%B%" -b %W%\rvk7m_%%m.blend -P %S%\limbread.py -- %W%\limb_7m_%%m.json >> %LOG% 2>&1
if "%GATEFAIL%"=="1" (echo %date% %time% CLIPGATE_BLOCKED >> %LOG% & echo CLIPGATE_BLOCKED > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 3)
echo %date% %time% RENDER_START >> %LOG%
"%B%" -b %W%\rvk7m_day.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7m S04 S06 S07 S08 S11 >> %W%\render_7m.log 2>&1
"%B%" -b %W%\rvk7m_interior.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7m S09 S10 >> %W%\render_7m.log 2>&1
"%B%" -b %W%\rvk7m_night.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7m S12 >> %W%\render_7m.log 2>&1
echo %date% %time% RENDER_END >> %LOG%
"%B%" -b --python %R%\pcencode.py -- %W%\frames_7m %W%\clips_7m >> %LOG% 2>&1
echo %date% %time% ENCODE_END >> %LOG%
set O=%W%\wt\render-test\rvk7\prev_7m
if not exist %O% mkdir %O%
copy /y %W%\clips_7m\*.mp4 %O%\ >> %LOG% 2>&1
copy /y %W%\limb_7m_*.json %O%\ >> %LOG% 2>&1
copy /y %W%\gate_7m_*.json %O%\ >> %LOG% 2>&1
powershell -NoProfile -Command "Get-Content %W%\render_7m.log -Tail 200 | Set-Content %O%\render_7m_tail.log; Get-Content %LOG% | Set-Content %O%\chain_7m.log" >> %LOG% 2>&1
echo %date% %time% %JOB% done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
cd /d %W%\wt
"%G%" add render-test/rvk7/prev_7m >> %LOG% 2>&1
"%G%" commit -m "rvk7m: pilot v9 clips S04-S12 (V9_QUEUE)" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-5kt6vs >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-5kt6vs >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
rmdir /s /q %W%\frames_7m
for /f %%c in ('"%G%" rev-parse --short HEAD') do set C=%%c
echo %date% %time% CHAIN_DONE %C% >> %LOG%
