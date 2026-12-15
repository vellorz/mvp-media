@echo off
rem rvk7n pilot v10 (Dec 15): owner v8 review (walk/body not Rick) + agent audit 2026-12-15_swarm + Codex T113. V9_QUEUE.md v10 list.
rem motion 7vfm7p 137ae1ae (+ seatbeat) (walkrig, turnpass 3/4 travel, gestphrase SNAP, posebeat, idlefloor BODYIDLE=0, snaphold, reactpass/propkeep ACTS, armclear),
rem camera alpiq3 93d23fb (camrick v16.1 KEEP S12:dad+grandma, v16 SIZE/CENTER, framecheck v2 blocking, camkick S11 only), sets yzrarr 6a71f892 (rickfinish a3acceee, harbourlift, storyprop, fgdress, propclear faed9935),
rem faces ygfz4h bbe12c42 (inkshadow auto side + head-sized px) (c419920d + lightside/skinpass skip char-excluded lamps) (face2cards/look16 black eyes + brows, bodycards16b stance cards, skinpass SK_AUTO E .88 G .22, inkshadow v4.1 auto side + lightside SIDES, headpass headroll),
rem nojoins (no J* wipes), clipgate snaphold exemption + clipgate_t097 WARN, limbread WARN. Waits for rvk7m done. Launch via WMI.
rem Waits for GPU_FREE_rvk7p. Writes only under D:\AI\MVP-render\rvk7. Launch via WMI.
set JOB=rvk7n
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set R=D:\AI\MVP-render\rvk3
set W=D:\AI\MVP-render\rvk7
set S=%W%\wt\render-test\rvk7
set LOG=%W%\chain_7n.log
set FAST=1
set PCT=100
set SPP=16
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
:wait
findstr /c:"rvk7m done" D:\AI\MVP-render\GPU_FREE_rvk7m.txt > nul 2> nul || (timeout /t 60 /nobreak > nul & goto wait)
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
for /f %%g in ('powershell -NoProfile -Command "[math]::Floor((Get-PSDrive D).Free/1GB)"') do set FREEGB=%%g
echo %date% %time% D_FREE_GB %FREEGB% >> %LOG%
if %FREEGB% lss 210 (echo DISK_GUARD_STOP >> %LOG% & echo DISK_GUARD_STOP > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 1)
rem pull late .py drop-ins (the .bat itself is already loaded)
cd /d %W%\wt
"%G%" pull --rebase origin claude/project-thread-5kt6vs >> %LOG% 2>&1
echo %date% %time% WT_HEAD >> %LOG%
"%G%" log -1 --format=%%h >> %LOG% 2>&1
cd /d %W%
if exist %W%\rvk7n_night.blend goto render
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
if exist %W%\c16n\bbe12c42.ok goto c16nok
if not exist %W%\c16n mkdir %W%\c16n
cd /d %W%\wt
"%G%" fetch origin claude/project-thread-ygfz4h >> %LOG% 2>&1
"%G%" archive --format=tar -o %W%\c16n.tar bbe12c42 costumes16 render-test/rvk3/bodycards16b render-test/rvk3/face2cards render-test/rvk3/look16 gap-audit/kit/face2 >> %LOG% 2>&1
cd /d %W%\c16n
tar -xf %W%\c16n.tar >> %LOG% 2>&1
del %W%\c16n.tar
echo ok> %W%\c16n\bbe12c42.ok
:c16nok
rem v9-only sidecars renamed (never deleted) so v10 runs on defaults
for %%x in (inkshadow_off.txt expoadd.txt framecheck_warn.txt facerelink.txt) do if exist %W%\%%x ren %W%\%%x %%x.v9
cd /d %W%
set FACEDIR=%W%\c16n\render-test\rvk3\face2cards
set LOOKDIR=%W%\c16n\render-test\rvk3\look16
set BODYDIR=%W%\c16n\render-test\rvk3\bodycards16b
set BEAN16=1
set KIDS=S11_boy
set C16=%W%\c16n
set C16HATS=%W%\c16n\costumes16\hats
set CASTJSON=%S%\cast.json
set WORDS=%S%\sound\vo_v2_narrator690.words.json
for %%m in (day interior night) do "%B%" -b %W%\rvk7_%%m.blend -P %S%\rvk7faces.py -- %W%\rvk7n_%%m.blend >> %LOG% 2>&1
for %%m in (day interior night) do "%B%" -b %W%\rvk7n_%%m.blend -P %S%\beanpass.py -- %W%\rvk7n_%%m.blend >> %LOG% 2>&1
for %%m in (day interior night) do "%B%" -b %W%\rvk7n_%%m.blend -P %S%\csoff.py -- %W%\rvk7n_%%m.blend >> %LOG% 2>&1
for %%m in (day interior night) do "%B%" -b %W%\rvk7n_%%m.blend -P %S%\propsettle.py -- %W%\rvk7n_%%m.blend >> %LOG% 2>&1
for %%m in (day interior night) do "%B%" -b %W%\rvk7n_%%m.blend -P %S%\nojoins.py -- %W%\rvk7n_%%m.blend >> %LOG% 2>&1
set N=%W%\rvk7n_night.blend
set I=%W%\rvk7n_interior.blend
set D=%W%\rvk7n_day.blend
"%B%" -b %N% -P %S%\sitfix.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\s12fix.py -- %N% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\s12calm.py -- %N% >> %LOG% 2>&1
set SITDIR=%BODYDIR%
"%B%" -b %N% -P %S%\seatlegs.py -- %N% >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\feetlock.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\walkcad.py -- %%f >> %LOG% 2>&1
set WALKBOB=0
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\posepass.py -- %%f >> %LOG% 2>&1
"%B%" -b %D% -P %S%\tests\pairstage.py -- %D% S06 S06_bookseller S06_fishwife 320 >> %LOG% 2>&1
"%B%" -b %I% -P %S%\leverfix.py -- %I% >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\insertfix.py -- %%f >> %LOG% 2>&1
"%B%" -b %I% -P %S%\pressinsert.py -- %I% >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\hatsleak.py -- %%f >> %LOG% 2>&1
set KRANGE=177-893
set KICKS=S11:746
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\camkick.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\camrick6.py -- %%f >> %LOG% 2>&1
rem walkrig after the final camera (near/far leg + 3/4 side from camrick v16), before actpass
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\walkrig.py -- %%f >> %LOG% 2>&1
set ACTS=S12_dad:read:771-834:N_journal,S10_printer:read:652-700:G_journal
set READWITH=S12_circ0,S12_circ1
"%B%" -b %N% -P %S%\actpass.py -- %N% >> %LOG% 2>&1
set READWITH=
"%B%" -b %I% -P %S%\actpass.py -- %I% >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\listenpass.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\pairturn.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\reactpass.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\eyeline.py -- apply %%f %LOOKDIR% >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\turnpass.py -- %%f >> %LOG% 2>&1
"%B%" -b %D% -P %S%\gestsnap.py -- %D% >> %LOG% 2>&1
"%B%" -b %D% -P %S%\gesthold.py -- %D% >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\gestphrase.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\posebeat.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\seatbeat.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\propkeep.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\throwfix.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\elbowpass.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\armclear.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\walkarms.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\handsmooth.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\idlefloor.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\snaphold.py -- %%f >> %LOG% 2>&1
set HP_MODE=drift
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\headpass.py -- %%f >> %LOG% 2>&1
set HP_MODE=
set ACTS=
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %C16%\costumes16\arms\mitt16.py -- %%f >> %LOG% 2>&1
"%B%" -b %D% -P %S%\rickfinish_post.py -- MODE=day SAVE=%D% >> %LOG% 2>&1
set PLANKC1=.20,.10,.04
set PLANKC2=.15,.075,.03
"%B%" -b %I% -P %S%\rickfinish_post.py -- MODE=interior SAVE=%I% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\rickfinish_post.py -- MODE=interior SAVE=%N% >> %LOG% 2>&1
"%B%" -b %D% -P %S%\harbourlift.py -- SAVE=%D% >> %LOG% 2>&1
"%B%" -b %D% -P %S%\storyprop.py -- MODE=day SAVE=%D% >> %LOG% 2>&1
"%B%" -b %I% -P %S%\storyprop.py -- MODE=interior SAVE=%I% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\storyprop.py -- MODE=night SAVE=%N% >> %LOG% 2>&1
"%B%" -b %D% -P %S%\fgdress.py -- SAVE=%D% >> %LOG% 2>&1
"%B%" -b %I% -P %S%\fgdress.py -- SAVE=%I% >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\propclear.py -- SAVE=%%f >> %LOG% 2>&1
set SK_E=.88
set SK_B=.06
set SK_G=.22
set BP_E=1.1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\skinside.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %C16%\costumes16\hats\hat3d_rick.py -- %%f STREAK >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %C16%\costumes16\shade\bodypass.py -- %%f >> %LOG% 2>&1
:render
set INKSHDIR=%W%\c16n\gap-audit\kit\face2\ink
set INKSH_AUTO=1
for %%m in (day interior night) do "%B%" -b %W%\rvk7n_%%m.blend -P %S%\nofs.py >> %LOG% 2>&1
set INKSH_AUTO=
set HP_MODE=fit
for %%m in (day interior night) do "%B%" -b %W%\rvk7n_%%m.blend -P %S%\headpass.py -- %W%\rvk7n_%%m.blend >> %LOG% 2>&1
set HP_MODE=
set GATEFAIL=0
"%B%" -b %W%\rvk7n_day.blend -P %S%\clipgate.py -- %W%\gate_7n_day.json S04 S06 S07 S08 S11 >> %LOG% 2>&1 || set GATEFAIL=1
"%B%" -b %W%\rvk7n_interior.blend -P %S%\clipgate.py -- %W%\gate_7n_interior.json S09 S10 >> %LOG% 2>&1 || set GATEFAIL=1
"%B%" -b %W%\rvk7n_night.blend -P %S%\clipgate.py -- %W%\gate_7n_night.json S12 >> %LOG% 2>&1 || set GATEFAIL=1
rem WARN-only checks (results pushed with the clips): Codex T097 clipgate patch, limbread
set GATE=warn
"%B%" -b %W%\rvk7n_day.blend -P %S%\clipgate_t097.py -- %W%\t097_7n_day.json S04 S06 S07 S08 S11 >> %LOG% 2>&1
"%B%" -b %W%\rvk7n_interior.blend -P %S%\clipgate_t097.py -- %W%\t097_7n_interior.json S09 S10 >> %LOG% 2>&1
"%B%" -b %W%\rvk7n_night.blend -P %S%\clipgate_t097.py -- %W%\t097_7n_night.json S12 >> %LOG% 2>&1
set GATE=
for %%m in (day interior night) do "%B%" -b %W%\rvk7n_%%m.blend -P %S%\limbread.py -- %W%\limb_7n_%%m.json >> %LOG% 2>&1
if "%GATEFAIL%"=="1" (echo %date% %time% CLIPGATE_BLOCKED >> %LOG% & echo CLIPGATE_BLOCKED > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 3)
echo %date% %time% RENDER_START >> %LOG%
"%B%" -b %W%\rvk7n_day.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7n S04 S06 S07 S08 S11 >> %W%\render_7n.log 2>&1
"%B%" -b %W%\rvk7n_interior.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7n S09 S10 >> %W%\render_7n.log 2>&1
"%B%" -b %W%\rvk7n_night.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7n S12 >> %W%\render_7n.log 2>&1
echo %date% %time% RENDER_END >> %LOG%
"%B%" -b --python %R%\pcencode.py -- %W%\frames_7n %W%\clips_7n >> %LOG% 2>&1
echo %date% %time% ENCODE_END >> %LOG%
set O=%W%\wt\render-test\rvk7\prev_7n
if not exist %O% mkdir %O%
copy /y %W%\clips_7n\*.mp4 %O%\ >> %LOG% 2>&1
copy /y %W%\limb_7n_*.json %O%\ >> %LOG% 2>&1
copy /y %W%\gate_7n_*.json %O%\ >> %LOG% 2>&1
copy /y %W%\t097_7n_*.json %O%\ >> %LOG% 2>&1
powershell -NoProfile -Command "Get-Content %W%\render_7n.log -Tail 200 | Set-Content %O%\render_7n_tail.log; Get-Content %LOG% | Set-Content %O%\chain_7n.log" >> %LOG% 2>&1
echo %date% %time% %JOB% done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
cd /d %W%\wt
"%G%" add render-test/rvk7/prev_7n >> %LOG% 2>&1
"%G%" commit -m "rvk7n: pilot v10 clips S04-S12" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-5kt6vs >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-5kt6vs >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
rmdir /s /q %W%\frames_7n
for /f %%c in ('"%G%" rev-parse --short HEAD') do set C=%%c
echo %date% %time% CHAIN_DONE %C% >> %LOG%