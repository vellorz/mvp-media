@echo off
rem rvk3e PREVIEW animatic (owner Dec 6 10:17Z: copy Rick's shot grammar). Blend rvk3d.blend + tools_v4 patch (camera plan per clause, yaw clamp, arms x0.68, S01 dropped).
rem Launch ONLY via WMI (never start /B). 50 % res, 6 spp. Output: rvk3e_preview.mp4 (captions burned, mix audio).
set JOB=rvk3e
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set W=D:\AI\MVP-render\rvk3
set T=%W%\wt\render-test\rvk3\tools_v4
set LOG=%W%\chain_e.log
set FAST=1
set PCT=50
set SPP=6
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
echo %date% %time% GPU_FREE_SEEN >> %LOG%
for /f %%g in ('powershell -NoProfile -Command "[math]::Floor((Get-PSDrive D).Free/1GB)"') do set FREEGB=%%g
echo %date% %time% D_FREE_GB %FREEGB% >> %LOG%
if %FREEGB% lss 210 (echo %date% %time% DISK_GUARD_STOP >> %LOG% & echo DISK_GUARD_STOP > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 1)
set N=0
:render
set /a N+=1
echo %date% %time% RENDER_TRY %N% >> %LOG%
"%B%" -b %W%\rvk3d.blend --threads 8 --python %T%\pcrender_v4.py -- %W%\frames_e S02 S03 S04 S06 S07 S08 S09 S10 S11 S12 S14 S15 S16 S17 S19 S20 S21 S23 S24 S25 S26 S27 >> %W%\render_e.log 2>&1
find "ALL_DONE" %W%\render_e.log > nul || (if %N% lss 3 goto render)
echo %date% %time% RENDER_END try %N% >> %LOG%
"C:\Users\artem\AppData\Local\Programs\Python\Python313\python.exe" %T%\assemble_v4.py %W%\frames_e %W%\rvk3e_preview.mp4 >> %LOG% 2>&1
echo %date% %time% ASSEMBLE_END >> %LOG%
echo %date% %time% %JOB% render+assemble done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt

