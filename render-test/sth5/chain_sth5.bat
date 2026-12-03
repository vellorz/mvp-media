@echo off
rem sth5 PC job chain (shared-rig/PC_JOB_CHAIN.md). Copy to D:\AI\MVP-render\sth5\chain_sth5.bat.
rem Expects: D:\AI\MVP-render\sth5\repo = clone of vellorz/mvp-media on claude/project-thread-uuvbfc (gc.auto 0),
rem          and sth5.blend, pcrender.py, pcencode.py copied into D:\AI\MVP-render\sth5 (blend joined, SHA checked).
set JOB=sth5
set PREV=lyn1
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set W=D:\AI\MVP-render\%JOB%
set LOG=%W%\chain.log
set FAST=1
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
:waitprev
if "%PREV%"=="" goto gpu
if exist D:\AI\MVP-render\GPU_FREE_%PREV%.txt goto gpu
timeout /t 60 /nobreak > nul
goto waitprev
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
echo %date% %time% GPU_FREE_SEEN, starting render >> %LOG%
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
set N=0
:render
set /a N+=1
echo %date% %time% RENDER_TRY %N% >> %LOG%
"%B%" -b %W%\sth5.blend --threads 8 --python %W%\pcrender.py -- %W%\frames S01 S02 S03 S04 S05 S06 S07 S08 S09 S10 S11 S12 S13 S14 S16 S17 >> %W%\render.log 2>&1
find "ALL_DONE" %W%\render.log > nul || (if %N% lss 3 goto render)
echo %date% %time% RENDER_END try %N% >> %LOG%
"%B%" -b --python %W%\pcencode.py -- %W%\frames %W%\clips >> %LOG% 2>&1
echo %date% %time% ENCODE_END >> %LOG%
rem ---- copy outputs into the clone ----
set O=%W%\repo\render-test\sth5\out
if not exist %O%\fgmask mkdir %O%\fgmask
copy /y %W%\clips\*.mp4 %O%\ >> %LOG% 2>&1
for /f "delims=" %%f in ('dir /s /b %W%\fg_0*.png 2^>nul ^| findstr /v /i "\\repo\\"') do copy /y "%%f" %O%\fgmask\ > nul
copy /y %W%\render.log %O%\ >> %LOG% 2>&1
rem ---- push ----
cd /d %W%\repo
git config gc.auto 0
git add -A render-test/sth5/out >> %LOG% 2>&1
git commit -m "sth5: clips, S08 fgmask, render.log" >> %LOG% 2>&1
for /L %%i in (1,1,4) do (git push origin HEAD:claude/project-thread-uuvbfc >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
for /f %%c in ('git rev-parse --short HEAD') do set C=%%c
echo %date% %time% %JOB% done, commit %C% > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
echo %date% %time% CHAIN_DONE %C% >> %LOG%
