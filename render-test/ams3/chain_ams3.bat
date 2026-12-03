@echo off
rem ams3 PC job chain (shared-rig/PC_JOB_CHAIN.md, owner rule Dec 3). Runs unattended; waits for GPU_FREE_sth5.txt and no blender.exe.
rem RC session: set B and REPO to this PC's real paths before launching (REPO = the mvp-media clone used for ams2 pushes,
rem on branch claude/project-thread-hipiwl), copy this package to D:\AI\MVP-render\ams3, then launch detached:
rem   start "" /B cmd /c D:\AI\MVP-render\ams3\chain_ams3.bat
set JOB=ams3
set PREV=sth5
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set REPO=D:\AI\MVP-render\repo\mvp-media
set W=D:\AI\MVP-render\%JOB%
set LOG=%W%\chain.log
cd /d %W%
echo %date% %time% CHAIN_START %JOB% waits for %PREV% >> %LOG%
if not exist %W%\ams.blend copy /b %W%\ams.blend.part0+%W%\ams.blend.part1 %W%\ams.blend >> %LOG% 2>&1
certutil -hashfile %W%\ams.blend SHA256 | find /I "2f150d3f5344a050ff2f30e1e3dea04751caf28bb2156ed4058bf7975b47a762" > nul || (echo %date% %time% SHA_MISMATCH >> %LOG% & echo %date% %time% ams3 FAILED sha mismatch > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & goto :eof)
:waitprev
if "%PREV%"=="" goto gpu
if exist D:\AI\MVP-render\GPU_FREE_%PREV%.txt goto gpu
timeout /t 60 /nobreak > nul
goto waitprev
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
echo %date% %time% GPU_FREE_SEEN start render >> %LOG%
nvidia-smi -q -d POWER | find /I "Power Limit" >> %LOG% 2>&1
rem ---- S10 + S16: GPU path (passed the ams2 compositor A/B) ----
set DENOISEGPU=1
set PERSIST=1
set COMPDEV=GPU
set N=0
:rgpu
set /a N+=1
"%B%" -b --threads 8 %W%\ams.blend --python %W%\pcrender.py -- %W%\frames S10 S16 >> %W%\render_gpu.log 2>&1
find "ALL_DONE" %W%\render_gpu.log > nul || (if %N% lss 3 goto rgpu)
echo %date% %time% RENDER_GPU_END try %N% >> %LOG%
rem ---- S11: CPU reference path (failed the ams2 A/B) ----
set DENOISEGPU=0
set PERSIST=0
set COMPDEV=CPU
set N=0
:rcpu
set /a N+=1
"%B%" -b --threads 8 %W%\ams.blend --python %W%\pcrender.py -- %W%\frames S11 >> %W%\render_cpu.log 2>&1
find "ALL_DONE" %W%\render_cpu.log > nul || (if %N% lss 3 goto rcpu)
echo %date% %time% RENDER_CPU_END try %N% >> %LOG%
rem ---- encode ----
"%B%" -b --python %W%\pcencode.py -- %W%\frames %W%\clips >> %LOG% 2>&1
echo %date% %time% ENCODE_END >> %LOG%
rem ---- push ----
cd /d %REPO%
git checkout claude/project-thread-hipiwl >> %LOG% 2>&1
git pull origin claude/project-thread-hipiwl >> %LOG% 2>&1
if not exist render-test\ams3\clips mkdir render-test\ams3\clips
copy /y %W%\clips\*.mp4 render-test\ams3\clips\ >> %LOG% 2>&1
copy /y %W%\chain.log render-test\ams3\chain.log > nul 2>&1
git add render-test/ams3/clips render-test/ams3/chain.log >> %LOG% 2>&1
git commit -m "ams3: PC re-render clips S10 S11 S16" >> %LOG% 2>&1
for /L %%i in (1,1,4) do (git push origin claude/project-thread-hipiwl >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
echo %date% %time% PUSH_FAILED >> %LOG%
:pushed
for /f %%c in ('git rev-parse --short HEAD') do set C=%%c
dir /b %W%\frames\S10 %W%\frames\S11 %W%\frames\S16 2>nul | find /c "f_" > %W%\nframes.txt
set /p NF=<%W%\nframes.txt
echo %date% %time% %JOB% done, commit %C%, frames %NF% of 391 > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
echo %date% %time% CHAIN_DONE %C% frames %NF% >> %LOG%
