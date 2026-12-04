@echo off
rem sth7 FULL render chain (2K, 16 spp, S08 32) (PC_JOB_CHAIN.md). Launch ONLY via WMI (wmic process call create), never start /B (dies when the Claude app updates).
rem Expects in D:\AI\MVP-render\sth7: sth7.blend (joined, SHA checked), pcrender.py, pcencode.py; wt = worktree of D:\AI\shared\mvp-media on claude/project-thread-uuvbfc.
set JOB=sth7
set PREV=sth7p
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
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
echo %date% %time% GPU_FREE_SEEN >> %LOG%
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
set N=0
:render
set /a N+=1
echo %date% %time% RENDER_TRY %N% >> %LOG%
"%B%" -b %W%\sth7.blend --threads 8 --python %W%\pcrender.py -- %W%\frames S01 S02 S03 S04 S05 S06 S07 S08 S09 S10 S11 S12 S13 S14 S15 S16 S17 >> %W%\render.log 2>&1
find "ALL_DONE" %W%\render.log > nul || (if %N% lss 3 goto render)
echo %date% %time% RENDER_END try %N% >> %LOG%
"%B%" -b --python %W%\pcencode.py -- %W%\frames %W%\clips >> %LOG% 2>&1
echo %date% %time% ENCODE_END >> %LOG%
set O=%W%\wt\render-test\sth7\out
if not exist %O%\fgmask mkdir %O%\fgmask
copy /y %W%\clips\*.mp4 %O%\ >> %LOG% 2>&1
for /L %%f in (770,1,904) do if exist %W%\frames\fgmask\fg_0%%f.png copy /y %W%\frames\fgmask\fg_0%%f.png %O%\fgmask\ > nul
for /L %%f in (770,1,904) do if exist %W%\fgmask\fg_0%%f.png copy /y %W%\fgmask\fg_0%%f.png %O%\fgmask\ > nul
copy /y %W%\render.log %O%\ >> %LOG% 2>&1
echo %date% %time% GPU released >> %LOG%
echo %date% %time% %JOB% render+encode done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
cd /d %W%\wt
"%G%" add render-test/sth7/out >> %LOG% 2>&1
"%G%" commit -m "sth7: full render clips, S08 fgmask, render.log" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-uuvbfc >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-uuvbfc >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
for /f %%c in ('"%G%" rev-parse --short HEAD') do set C=%%c
echo %date% %time% CHAIN_DONE %C% >> %LOG%
echo %C% > %W%\PUSHED_sth7.txt
