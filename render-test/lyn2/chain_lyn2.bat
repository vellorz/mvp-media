@echo off
rem lyn2 (Lyon camera fixes): re-render ONLY shots S01, S05, S18 (about 205 frames, ~30 min) from the lyn1 blend with three camera paths fixed.
rem Queued after Amsterdam (waits on GPU_FREE_ams3.txt). Owner standing OK (Dec 3 15:10Z) covers Lyon render/encode/push chains.
set JOB=lyn2
set PREV=ams3
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set W=D:\AI\MVP-render\lyn2
set L1=D:\AI\MVP-render\lyn1
set LOG=%W%\chain.log
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
:waitprev
if exist D:\AI\MVP-render\GPU_FREE_%PREV%.txt goto gpu
timeout /t 60 /nobreak > nul
goto waitprev
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
copy /y %L1%\pcrender.py %W%\ > nul
copy /y %L1%\speed_lyn.py %W%\ > nul
if not exist %W%\lyn2.blend "%B%" -b %L1%\lyn.blend --python %W%\fix_lyn2.py -- %W%\lyn2.blend >> %LOG% 2>&1
find "FIX_OK" %LOG% > nul || (echo %date% %time% FIX_FAILED >> %LOG% & goto end)
set N=0
:render
set /a N+=1
"%B%" -b --threads 8 %W%\lyn2.blend --python %W%\pcrender.py -- %W%\frames S01 S05 S18 >> %W%\render.log 2>&1
find "ALL_DONE" %W%\render.log > nul || (if %N% lss 3 goto render)
echo %date% %time% RENDER_END try %N% >> %LOG%
"%B%" -b --python %L1%\pcencode.py -- %W%\frames %W%\clips >> %LOG% 2>&1
rem ---- push with PortableGit from a fresh worktree of D:\AI\shared\mvp-media (repo-local GCM helper) ----
cd /d D:\AI\shared\mvp-media
"%G%" fetch origin claude/project-thread-a76lkz >> %LOG% 2>&1
if exist D:\AI\MVP-render\lyn2_push "%G%" worktree remove --force D:\AI\MVP-render\lyn2_push >> %LOG% 2>&1
"%G%" worktree add --detach D:\AI\MVP-render\lyn2_push origin/claude/project-thread-a76lkz >> %LOG% 2>&1
mkdir D:\AI\MVP-render\lyn2_push\render-test\lyn2\clips
copy /y %W%\clips\*.mp4 D:\AI\MVP-render\lyn2_push\render-test\lyn2\clips\ > nul
copy /y %LOG% D:\AI\MVP-render\lyn2_push\render-test\lyn2\chain_pc.log > nul
cd /d D:\AI\MVP-render\lyn2_push
"%G%" add render-test/lyn2 >> %LOG% 2>&1
"%G%" -c user.name=vellorz -c user.email=vellorz@users.noreply.github.com commit -m "lyn2: PC re-render of S01, S05, S18 (camera fixes)" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" push origin HEAD:claude/project-thread-a76lkz >> %LOG% 2>&1 && goto pushed) & ("%G%" pull --rebase origin claude/project-thread-a76lkz >> %LOG% 2>&1) & timeout /t 20 /nobreak > nul
:pushed
for /f %%c in ('"%G%" rev-parse --short HEAD') do set C=%%c
:end
echo %date% %time% %JOB% done, commit %C% > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
echo %date% %time% CHAIN_DONE %C% >> %LOG%
