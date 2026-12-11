@echo off
rem rvk7l pilot v8 (relaunch 2, owner v6 notes) = pressinsert b215bae (S10 page clears G_pressbed) + actpass read (S12 dad reads the journal up at his face, 7vfm7p f2fcc96) + csoff (no CS_ contact-shadow rectangles/haze) + clipgate SHADOWCARD/page-in-bed + camrick v10 alpiq3 490f393 (sha fecf37de) + v7 + camrick v9 alpiq3 4c64472 (sha 57a0330b, pop fix + TAIL; KICKS) + camkick KICKMAX (7vfm7p ce9cb77, KRANGE=177-893: kicks S07 452, S11 746 only -> drop whoosh cues 507/804 from the mix) + actpass (no-op w/o ACTS) + hunch v3 + clipgate CAMPOP + motion 7vfm7p 0295cd3 (listenpass on all blends with LEADS + FACEDIR, posepass (no-op without POSES), seatlegs straight legs + lap arms) + bodycards16b ygfz4h 908b0bbd (seam-free legs incl. walkcards) + bean16 kidpost KIDS=S11_boy + headpass 908b0bbd (posetilt); frames deleted only after a successful push. v7 = v6 + camrick v6 (alpiq3 2b590d7, sha 32087ec4: v5 damping + crash entry push) + headpass HP_MODE=fit LAST before the gate (ygfz4h 04a79ed8) + handsmooth .025 (7vfm7p aa8ccc0) + motion batch 7vfm7p 01150f6 (walkcad after feetlock with walkcards16 ygfz4h 469bb553 in BODYDIR, pairturn before eyeline, idlefloor HANDMAX .07). v6 = v5 + owner v4 fixes (motion 7vfm7p 8c446b1 walkarms/handsmooth, c2b6d43 seatlegs/pressinsert/leverfix/walkbob, idlefloor) + feetlock (7vfm7p 9864102) + S06 pairstage (d6e3183) + gesthold lead holds (6dd62c6) + propsettle (standing props onto real surfaces) + CLIPGATE (blocking contact/clip gate before render). v5 = v4 + rule 691 bean body (ygfz4h 82e81ce5 bodycards16b + beanpass), seatlegs (7vfm7p 37734f4, SITDIR), sets yzrarr 2eec613f post-pass (painted floors + rug, PLANKC warmer for Standard view). v4 was: rvk7h pilot v4 = full DEFAULT_BUILD step 4 order from rvk7_*.blend (motion 7vfm7p eafc496, sets yzrarr 15c859d, s12fix). was: rvk7g pilot (= rvk7f + motion sitfix/eyeline, 7vfm7p b22e8ac) (Dec 9): rvk7p + owner-approved faces/costumes (faces thread ygfz4h ac5add2: face2cards, bodycards16, hat3d_rick, body16 shoulders).
rem Waits for GPU_FREE_rvk7p. Writes only under D:\AI\MVP-render\rvk7. Launch via WMI.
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
echo %date% %time% CHAIN_START %JOB% >> %LOG%
:wait
findstr /c:"rvk7k done" D:\AI\MVP-render\GPU_FREE_rvk7k.txt > nul 2> nul || (timeout /t 60 /nobreak > nul & goto wait)
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
for /f %%g in ('powershell -NoProfile -Command "[math]::Floor((Get-PSDrive D).Free/1GB)"') do set FREEGB=%%g
echo %date% %time% D_FREE_GB %FREEGB% >> %LOG%
if %FREEGB% lss 210 (echo DISK_GUARD_STOP >> %LOG% & echo DISK_GUARD_STOP > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 1)
if exist %W%\rvk7l_night.blend goto render
cd /d %W%\wt
"%G%" fetch origin claude/project-thread-ygfz4h >> %LOG% 2>&1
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
cd /d %W%
set FACEDIR=%W%\c16\render-test\rvk3\face2cards
set BODYDIR=%W%\c16k\render-test\rvk3\bodycards16b
set BEAN16=1
set KIDS=S11_boy
set C16=%W%\c16k
set C16HATS=%W%\c16\costumes16\hats
set CASTJSON=%S%\cast.json
for %%m in (day interior night) do "%B%" -b %W%\rvk7_%%m.blend -P %S%\rvk7faces.py -- %W%\rvk7l_%%m.blend >> %LOG% 2>&1
for %%m in (day interior night) do "%B%" -b %W%\rvk7l_%%m.blend -P %S%\beanpass.py -- %W%\rvk7l_%%m.blend >> %LOG% 2>&1
for %%m in (day interior night) do "%B%" -b %W%\rvk7l_%%m.blend -P %S%\csoff.py -- %W%\rvk7l_%%m.blend >> %LOG% 2>&1
for %%m in (day interior night) do "%B%" -b %W%\rvk7l_%%m.blend -P %S%\propsettle.py -- %W%\rvk7l_%%m.blend >> %LOG% 2>&1
set N=%W%\rvk7l_night.blend
set I=%W%\rvk7l_interior.blend
set D=%W%\rvk7l_day.blend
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
set ACTS=S12_dad:read:789-834:N_journal
"%B%" -b %N% -P %S%\actpass.py -- %N% >> %LOG% 2>&1
set ACTS=
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\listenpass.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\pairturn.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\eyeline.py -- apply %%f %S%\look >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\walkbob.py -- %%f >> %LOG% 2>&1
"%B%" -b %D% -P %S%\gestsnap.py -- %D% >> %LOG% 2>&1
"%B%" -b %D% -P %S%\gesthold.py -- %D% >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\walkarms.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\handsmooth.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\headpass.py -- %%f >> %LOG% 2>&1
for %%f in (%D% %I% %N%) do "%B%" -b %%f -P %S%\idlefloor.py -- %%f >> %LOG% 2>&1
"%B%" -b %D% -P %S%\rickfinish_post.py -- MODE=day SAVE=%D% >> %LOG% 2>&1
set PLANKC1=.20,.10,.04
set PLANKC2=.15,.075,.03
"%B%" -b %I% -P %S%\rickfinish_post.py -- MODE=interior SAVE=%I% >> %LOG% 2>&1
"%B%" -b %N% -P %S%\rickfinish_post.py -- MODE=interior SAVE=%N% >> %LOG% 2>&1
:render
for %%m in (day interior night) do "%B%" -b %W%\rvk7l_%%m.blend -P %S%\nofs.py >> %LOG% 2>&1
set HP_MODE=fit
for %%m in (day interior night) do "%B%" -b %W%\rvk7l_%%m.blend -P %S%\headpass.py -- %W%\rvk7l_%%m.blend >> %LOG% 2>&1
set HP_MODE=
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
