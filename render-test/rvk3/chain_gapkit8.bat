@echo off
rem gapkit8 (Dec 6 16:25Z, queued by the Reykjavik thread for the research thread): rickify v8 (tkrtgf 19afc6e+, RK_PAINTSKY=1) with RK_SLAB=1 on rvk4c.blend (read-only, File Output nodes muted so D:\AI\MVP-render\rvk3\fgmask is untouched), 9 shot-mid stills before/after at 50 % = 720x1280.
rem gapkit8: Rick environment tests (thread "Close every gap to Rick's style", Dec 6 2026).
rem  v3: rickify with per-shot cameras (sc["shots"] / cam_<shot>) only. was: rickify v2 (Standard + MHC grade, calm surfaces) + kit v2 (slab street, painted room). (a) rickify before/after stills of the existing rvk3d.blend (opened read-only, never saved)
rem  (b) kit look tests (street + interior) at full 1440x2560 for the owner's approval package
rem Waits for GPU_FREE_rvk4 (Reykjavik first). Launch ONLY via WMI/Task Scheduler (PC_JOB_CHAIN.md), never start /B.
set JOB=gapkit8
set PREV=gapkit7
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set W=D:\AI\MVP-render\gapkit
set LOG=%W%\chain_gapkit8.log
set PH_CACHE=D:/AI/MVP-render/phcache
if not exist %W% mkdir %W%
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
rem worktree of my branch (scripts in, results out)
"%G%" -C D:\AI\shared\mvp-media fetch origin claude/project-thread-tkrtgf >> %LOG% 2>&1
if not exist %W%\wt8 "%G%" -C D:\AI\shared\mvp-media worktree add --detach %W%\wt8 FETCH_HEAD >> %LOG% 2>&1
cd /d %W%\wt8
"%G%" reset --hard FETCH_HEAD >> %LOG% 2>&1
"%G%" checkout -B claude/project-thread-tkrtgf FETCH_HEAD >> %LOG% 2>&1
cd /d %W%
:waitprev
if exist D:\AI\MVP-render\GPU_FREE_%PREV%.txt goto gpu
timeout /t 60 /nobreak > nul
goto waitprev
:gpu
tasklist /FI "IMAGENAME eq blender.exe" | find /I "blender.exe" > nul && (timeout /t 60 /nobreak > nul & goto gpu)
for /f %%g in ('powershell -NoProfile -Command "[math]::Floor((Get-PSDrive D).Free/1GB)"') do set FREEGB=%%g
echo %date% %time% D_FREE_GB %FREEGB% >> %LOG%
if %FREEGB% lss 210 (echo %date% %time% DISK_GUARD_STOP >> %LOG% & echo DISK_GUARD_STOP > D:\AI\MVP-render\GPU_FREE_%JOB%.txt & exit /b 1)
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
set K=%W%\wt8\gap-audit\kit
if not exist %W%\out8 mkdir %W%\out8
set RK_SLAB=1
set RK_PAINTSKY=1
"%B%" -b D:\AI\MVP-render\rvk3\rvk4c.blend --threads 8 --python-expr "import bpy; [setattr(n,'mute',True) for s in bpy.data.scenes if s.node_tree for n in s.node_tree.nodes if n.type=='OUTPUT_FILE']" --python %K%\rickify.py -- %W%\out8 auto9 50 48 both > %W%\rickify8.log 2>&1
echo %date% %time% RICKIFY_END >> %LOG%
echo %date% %time% KIT_END >> %LOG%
echo %date% %time% %JOB% done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
rem push results (our own renders only; public repo: never Rick frames)
cd /d %W%\wt8
if not exist gap-audit\results\gapkit8 mkdir gap-audit\results\gapkit8
copy /y %W%\out8\*.png gap-audit\results\gapkit8\ >> %LOG% 2>&1
dir %W%\out8 > gap-audit\results\gapkit8\out_listing.txt
copy /y %W%\rickify8.log gap-audit\results\gapkit8\ >> %LOG% 2>&1
copy /y %LOG% gap-audit\results\gapkit8\ >> %LOG% 2>&1
"%G%" add gap-audit/results/gapkit8 >> %LOG% 2>&1
"%G%" commit -m "gapkit8: rickify v8 (painted sky) before/after on rvk4c" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-tkrtgf >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-tkrtgf >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
echo %date% %time% CHAIN_DONE >> %LOG%
