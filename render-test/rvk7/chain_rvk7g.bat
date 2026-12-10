@echo off
rem rvk7g pilot (= rvk7f + motion sitfix/eyeline, 7vfm7p b22e8ac) (Dec 9): rvk7p + owner-approved faces/costumes (faces thread ygfz4h ac5add2: face2cards, bodycards16, hat3d_rick, body16 shoulders).
rem Waits for GPU_FREE_rvk7p. Writes only under D:\AI\MVP-render\rvk7. Launch via WMI.
set JOB=rvk7g
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set R=D:\AI\MVP-render\rvk3
set W=D:\AI\MVP-render\rvk7
set S=%W%\wt\render-test\rvk7
set LOG=%W%\chain_7g.log
set FAST=1
set PCT=100
set SPP=16
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
:wait
if not exist D:\AI\MVP-render\GPU_FREE_rvk7f.txt (timeout /t 60 /nobreak > nul & goto wait)
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
for /f %%g in ('powershell -NoProfile -Command "[math]::Floor((Get-PSDrive D).Free/1GB)"') do set FREEGB=%%g
echo %date% %time% D_FREE_GB %FREEGB% >> %LOG%
if %FREEGB% lss 210 (echo DISK_GUARD_STOP >> %LOG% & echo DISK_GUARD_STOP > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 1)
if exist %W%\rvk7g_night.blend goto render
cd /d %W%\wt
"%G%" fetch origin claude/project-thread-ygfz4h >> %LOG% 2>&1
if not exist %W%\c16 mkdir %W%\c16
"%G%" archive --format=tar -o %W%\c16.tar ac5add2 costumes16 render-test/rvk3/face2cards render-test/rvk3/bodycards16 >> %LOG% 2>&1
cd /d %W%\c16
tar -xf %W%\c16.tar >> %LOG% 2>&1
del %W%\c16.tar
cd /d %W%
set FACEDIR=%W%\c16\render-test\rvk3\face2cards
set BODYDIR=%W%\c16\render-test\rvk3\bodycards16
set C16HATS=%W%\c16\costumes16\hats
set CASTJSON=%S%\cast.json
for %%m in (day interior night) do "%B%" -b %W%\rvk7_%%m.blend -P %S%\rvk7faces.py -- %W%\rvk7f_%%m.blend >> %LOG% 2>&1
find /c "RVK7FACES_OK" %LOG% >> %LOG%
"%B%" -b %W%\rvk7f_night.blend -P %S%\sitfix.py -- %W%\rvk7f_night_sit.blend >> %LOG% 2>&1
"%B%" -b %W%\rvk7f_day.blend -P %S%\eyeline.py -- apply %W%\rvk7g_day.blend %S%\look >> %LOG% 2>&1
"%B%" -b %W%\rvk7f_interior.blend -P %S%\eyeline.py -- apply %W%\rvk7g_interior.blend %S%\look >> %LOG% 2>&1
"%B%" -b %W%\rvk7f_night_sit.blend -P %S%\eyeline.py -- apply %W%\rvk7g_night.blend %S%\look >> %LOG% 2>&1
del %W%\rvk7f_day.blend %W%\rvk7f_interior.blend %W%\rvk7f_night.blend %W%\rvk7f_night_sit.blend
:render
if not exist %W%\sets_done.txt (
"%B%" -b %W%\rvk7g_night.blend -P %S%\s12fix.py -- %W%\rvk7g_night.blend >> %LOG% 2>&1
"%B%" -b %W%\rvk7g_interior.blend -P %S%\leverfix.py -- %W%\rvk7g_interior.blend >> %LOG% 2>&1
"%B%" -b %W%\rvk7g_day.blend -P %S%\insertfix.py -- %W%\rvk7g_day.blend >> %LOG% 2>&1
"%B%" -b %W%\rvk7g_interior.blend -P %S%\insertfix.py -- %W%\rvk7g_interior.blend >> %LOG% 2>&1
"%B%" -b %W%\rvk7g_night.blend -P %S%\insertfix.py -- %W%\rvk7g_night.blend >> %LOG% 2>&1
"%B%" -b %W%\rvk7g_day.blend -P %S%\rickfinish_post.py -- MODE=day SAVE=%W%\rvk7g_day.blend >> %LOG% 2>&1
"%B%" -b %W%\rvk7g_interior.blend -P %S%\rickfinish_post.py -- MODE=interior SAVE=%W%\rvk7g_interior.blend >> %LOG% 2>&1
"%B%" -b %W%\rvk7g_night.blend -P %S%\rickfinish_post.py -- MODE=interior SAVE=%W%\rvk7g_night.blend >> %LOG% 2>&1
echo sets > %W%\sets_done.txt
)
for %%m in (day interior night) do "%B%" -b %W%\rvk7g_%%m.blend -P %S%\nofs.py >> %LOG% 2>&1
echo %date% %time% RENDER_START >> %LOG%
"%B%" -b %W%\rvk7g_day.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7g S04 S06 S07 S08 S11 >> %W%\render_7g.log 2>&1
"%B%" -b %W%\rvk7g_interior.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7g S09 S10 >> %W%\render_7g.log 2>&1
"%B%" -b %W%\rvk7g_night.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7g S12 >> %W%\render_7g.log 2>&1
echo %date% %time% RENDER_END >> %LOG%
"%B%" -b --python %R%\pcencode.py -- %W%\frames_7g %W%\clips_7g >> %LOG% 2>&1
echo %date% %time% ENCODE_END >> %LOG%
set O=%W%\wt\render-test\rvk7\prev_7g
if not exist %O% mkdir %O%
copy /y %W%\clips_7g\*.mp4 %O%\ >> %LOG% 2>&1
powershell -NoProfile -Command "Get-Content %W%\render_7g.log -Tail 200 | Set-Content %O%\render_7g_tail.log; Get-Content %LOG% | Set-Content %O%\chain_7g.log" >> %LOG% 2>&1
rmdir /s /q %W%\frames_7g
del %W%\sets_done.txt
echo %date% %time% %JOB% done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
cd /d %W%\wt
"%G%" add render-test/rvk7/prev_7g >> %LOG% 2>&1
"%G%" commit -m "rvk7g: pilot v3 clips S04-S12 (approved faces/costumes + sitfix + eyeline)" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-5kt6vs >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-5kt6vs >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
for /f %%c in ('"%G%" rev-parse --short HEAD') do set C=%%c
echo %date% %time% CHAIN_DONE %C% >> %LOG%
