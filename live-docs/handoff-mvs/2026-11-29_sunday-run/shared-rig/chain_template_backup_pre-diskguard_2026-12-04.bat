@echo off
rem PC job chain template (PC_JOB_CHAIN.md). Copy to D:\AI\MVP-render\<job>\chain_<job>.bat and fill the SET lines.
set JOB=lyn1
set PREV=
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set W=D:\AI\MVP-render\%JOB%
set LOG=%W%\chain.log
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
:waitprev
if "%PREV%"=="" goto gpu
if exist D:\AI\MVP-render\GPU_FREE_%PREV%.txt goto gpu
timeout /t 60 /nobreak > nul
goto waitprev
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
set N=0
:render
set /a N+=1
"%B%" -b --threads 8 %W%\%JOB%.blend --python %W%\pcrender.py -- %W%\frames >> %W%\render.log 2>&1
find "ALL_DONE" %W%\render.log > nul || (if %N% lss 3 goto render)
echo %date% %time% RENDER_END try %N% >> %LOG%
rem ---- extra passes (masks etc.) and encode: one line each, same rerun pattern ----
"%B%" -b --python %W%\pcencode.py -- %W%\frames %W%\clips >> %LOG% 2>&1
rem ---- push ----
cd /d %W%\repo
git add -A render-test >> %LOG% 2>&1
git commit -m "%JOB%: PC render outputs" >> %LOG% 2>&1
for /L %%i in (1,1,4) do (git push origin HEAD >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
for /f %%c in ('git rev-parse --short HEAD') do set C=%%c
echo %date% %time% %JOB% done, commit %C% > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
echo %date% %time% CHAIN_DONE %C% >> %LOG%
