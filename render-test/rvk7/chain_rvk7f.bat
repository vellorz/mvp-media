@echo off
rem rvk7f pilot (Dec 9): rvk7p + owner-approved faces/costumes (faces thread ygfz4h ac5add2: face2cards, bodycards16, hat3d_rick, body16 shoulders).
rem Waits for GPU_FREE_rvk7p. Writes only under D:\AI\MVP-render\rvk7. Launch via WMI.
set JOB=rvk7f
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set R=D:\AI\MVP-render\rvk3
set W=D:\AI\MVP-render\rvk7
set S=%W%\wt\render-test\rvk7
set LOG=%W%\chain_7f.log
set FAST=1
set PCT=100
set SPP=16
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
:wait
if not exist D:\AI\MVP-render\GPU_FREE_rvk7p.txt (timeout /t 60 /nobreak > nul & goto wait)
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
for /f %%g in ('powershell -NoProfile -Command "[math]::Floor((Get-PSDrive D).Free/1GB)"') do set FREEGB=%%g
echo %date% %time% D_FREE_GB %FREEGB% >> %LOG%
if %FREEGB% lss 210 (echo DISK_GUARD_STOP >> %LOG% & echo DISK_GUARD_STOP > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 1)
if exist %W%\rvk7f_night.blend goto render
cd /d %W%\wt
"%G%" fetch origin claude/project-thread-ygfz4h >> %LOG% 2>&1
if not exist %W%\c16 mkdir %W%\c16
"%G%" archive --format=tar -o %W%\c16.tar FETCH_HEAD costumes16 render-test/rvk3/face2cards render-test/rvk3/bodycards16 >> %LOG% 2>&1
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
:render
for %%m in (day interior night) do "%B%" -b %W%\rvk7f_%%m.blend -P %S%\nofs.py >> %LOG% 2>&1
echo %date% %time% RENDER_START >> %LOG%
"%B%" -b %W%\rvk7f_day.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7f S04 S06 S07 S08 S11 >> %W%\render_7f.log 2>&1
"%B%" -b %W%\rvk7f_interior.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7f S09 S10 >> %W%\render_7f.log 2>&1
"%B%" -b %W%\rvk7f_night.blend --threads 8 --python %R%\pcrender.py -- %W%\frames_7f S12 >> %W%\render_7f.log 2>&1
echo %date% %time% RENDER_END >> %LOG%
"%B%" -b --python %R%\pcencode.py -- %W%\frames_7f %W%\clips_7f >> %LOG% 2>&1
echo %date% %time% ENCODE_END >> %LOG%
set O=%W%\wt\render-test\rvk7\prev_7f
if not exist %O% mkdir %O%
copy /y %W%\clips_7f\*.mp4 %O%\ >> %LOG% 2>&1
powershell -NoProfile -Command "Get-Content %W%\render_7f.log -Tail 200 | Set-Content %O%\render_7f_tail.log; Get-Content %LOG% | Set-Content %O%\chain_7f.log" >> %LOG% 2>&1
rmdir /s /q %W%\frames_7f
echo %date% %time% %JOB% done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
cd /d %W%\wt
"%G%" add render-test/rvk7/prev_7f >> %LOG% 2>&1
"%G%" commit -m "rvk7f: pilot v3 clips S04-S12 (approved faces/costumes)" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-5kt6vs >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-5kt6vs >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
for /f %%c in ('"%G%" rev-parse --short HEAD') do set C=%%c
echo %date% %time% CHAIN_DONE %C% >> %LOG%
