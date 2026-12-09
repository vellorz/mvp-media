@echo off
rem rvk7p pilot (Dec 9, resume thread): owner pilot fixes + sets kit v1.1 + face2 cards as post-passes on rvk6p.blend, S04-S12 at 2K.
rem Expects: D:\AI\MVP-render\rvk3\rvk6p.blend (sha 9a1bce73...), D:\AI\MVP-render\rvk3\pcrender.py + pcencode.py,
rem W\wt = worktree of D:\AI\shared\mvp-media on claude/project-thread-5kt6vs (scripts in wt\render-test\rvk7), W\face2cards optional.
set JOB=rvk7p
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set R=D:\AI\MVP-render\rvk3
set W=D:\AI\MVP-render\rvk7
set S=%W%\wt\render-test\rvk7
set LOG=%W%\chain_7p.log
set FAST=1
set PCT=100
set SPP=16
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
for /f %%g in ('powershell -NoProfile -Command "[math]::Floor((Get-PSDrive D).Free/1GB)"') do set FREEGB=%%g
echo %date% %time% D_FREE_GB %FREEGB% >> %LOG%
if %FREEGB% lss 210 (echo DISK_GUARD_STOP >> %LOG% & echo DISK_GUARD_STOP > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 1)
if exist %W%\rvk7_night.blend goto render
"%B%" -b %R%\rvk6p.blend -P %S%\rvk7patch.py -- %W%\p1.blend >> %LOG% 2>&1
set SITDIR=%S%\sit
"%B%" -b %W%\p1.blend -P %S%\rvk7patch2.py -- %W%\p2.blend >> %LOG% 2>&1
"%B%" -b %W%\p2.blend -P %S%\rvk7patch3.py -- %W%\p3.blend >> %LOG% 2>&1
"%B%" -b %W%\p3.blend -P %S%\rvk7patch4.py -- %W%\p4.blend >> %LOG% 2>&1
set FACEDIR=%W%\face2cards
"%B%" -b %W%\p4.blend -P %S%\facecards.py -- %W%\p5.blend >> %LOG% 2>&1
"%B%" -b %W%\p5.blend -P %S%\daysky.py -- %W%\p5d.blend >> %LOG% 2>&1
"%B%" -b %W%\p5d.blend -P %S%\rickfinish_post.py -- MODE=day SAVE=%W%\rvk7_day.blend >> %LOG% 2>&1
"%B%" -b %W%\p5.blend -P %S%\rickfinish_post.py -- MODE=interior SAVE=%W%\rvk7_interior.blend >> %LOG% 2>&1
"%B%" -b %W%\p5.blend -P %S%\rickfinish_post.py -- MODE=night SAVE=%W%\rvk7_night.blend >> %LOG% 2>&1
find /c "RVK7PATCH_OK" %LOG% >> %LOG%
find /c "FACECARDS_OK" %LOG% >> %LOG%
del %W%\p1.blend %W%\p2.blend %W%\p3.blend %W%\p4.blend %W%\p5d.blend
:render
for %%m in (day interior night) do "%B%" -b %W%\rvk7_%%m.blend -P %S%\nofs.py >> %LOG% 2>&1
echo %date% %time% RENDER_START >> %LOG%
"%B%" -b %W%\rvk7_day.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7p S04 S06 S07 S08 S11 >> %W%\render_7p.log 2>&1
"%B%" -b %W%\rvk7_interior.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7p S09 S10 >> %W%\render_7p.log 2>&1
"%B%" -b %W%\rvk7_night.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7p S12 >> %W%\render_7p.log 2>&1
echo %date% %time% RENDER_END >> %LOG%
"%B%" -b --python %R%\pcencode.py -- %W%\frames_7p %W%\clips_7p >> %LOG% 2>&1
echo %date% %time% ENCODE_END >> %LOG%
set O=%W%\wt\render-test\rvk7\prev_7p
if not exist %O% mkdir %O%
copy /y %W%\clips_7p\*.mp4 %O%\ >> %LOG% 2>&1
powershell -NoProfile -Command "Get-Content %W%\render_7p.log -Tail 200 | Set-Content %O%\render_7p_tail.log; Get-Content %LOG% | Set-Content %O%\chain_7p.log" >> %LOG% 2>&1
rmdir /s /q %W%\frames_7p
echo %date% %time% %JOB% done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
cd /d %W%\wt
"%G%" add render-test/rvk7/prev_7p >> %LOG% 2>&1
"%G%" commit -m "rvk7p: pilot v2 clips S04-S12 (2K)" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-5kt6vs >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-5kt6vs >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
for /f %%c in ('"%G%" rev-parse --short HEAD') do set C=%%c
echo %date% %time% CHAIN_DONE %C% >> %LOG%
