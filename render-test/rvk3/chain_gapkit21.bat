@echo off
rem gapkit21 (Dec 7 01:30Z, research thread: v20 code on rvk4d_out15 (head ink EGG_IN 18, BOUT 11, G51 faces, proud no blush, rule 605 3/4 torsos), ring 0, head k 0.15, top 0.12, desat 0-0.02, day sky, ground sat 0.55, sat 0.98 (+ v16 ink fix, head ramp) at tkrtgf cac4a4d2, RK_ env checked in the rickify log before push). was: gapkit9 (Dec 6 16:25Z, queued by the Reykjavik thread for the research thread): rickify v9 (tkrtgf 85a825e+, RK_PAINTSKY=1, RK_NOPROPINK=1) with RK_SLAB=1 on rvk4c.blend (read-only, File Output nodes muted so D:\AI\MVP-render\rvk3\fgmask is untouched), 9 shot-mid stills before/after at 50 % = 720x1280.
rem gapkit21: Rick environment tests (thread "Close every gap to Rick's style", Dec 6 2026).
rem  v3: rickify with per-shot cameras (sc["shots"] / cam_<shot>) only. was: rickify v2 (Standard + MHC grade, calm surfaces) + kit v2 (slab street, painted room). (a) rickify before/after stills of the existing rvk3d.blend (opened read-only, never saved)
rem  (b) kit look tests (street + interior) at full 1440x2560 for the owner's approval package
rem Waits for GPU_FREE_rvk4 (Reykjavik first). Launch ONLY via WMI/Task Scheduler (PC_JOB_CHAIN.md), never start /B.
set JOB=gapkit21
set PREV=gapkit20
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set G=D:\AI\tools\PortableGit\cmd\git.exe
set W=D:\AI\MVP-render\gapkit
set LOG=%W%\chain_gapkit21.log
set PH_CACHE=D:/AI/MVP-render/phcache
if not exist %W% mkdir %W%
cd /d %W%
echo %date% %time% CHAIN_START %JOB% >> %LOG%
rem worktree of my branch (scripts in, results out)
"%G%" -C D:\AI\shared\mvp-media fetch origin claude/project-thread-tkrtgf >> %LOG% 2>&1
if not exist %W%\wt21 "%G%" -C D:\AI\shared\mvp-media worktree add --detach %W%\wt21 FETCH_HEAD >> %LOG% 2>&1
cd /d %W%\wt21
"%G%" reset --hard cac4a4d2 >> %LOG% 2>&1
"%G%" checkout -B claude/project-thread-tkrtgf cac4a4d2 >> %LOG% 2>&1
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
set K=%W%\wt21\gap-audit\kit
if not exist %W%\out21 mkdir %W%\out21
set RK_SLAB=1
set RK_PAINTSKY=1
set RK_NOPROPINK=1
set RK_CHARINK=1
set RK_RING=0
set RK_COLOUR=1
set RK_HEADRAMP=1
set RK_SKYPAL=day
set RK_GROUNDSAT=0.55
set RK_SAT=0.98
set RK_HEADK=0.15
set RK_TOPAMT=0.12
set RK_DESAT_LO=0.0
set RK_DESAT_HI=0.02
echo %date% %time% ENV RK_SLAB=%RK_SLAB% RK_PAINTSKY=%RK_PAINTSKY% RK_NOPROPINK=%RK_NOPROPINK% RK_CHARINK=%RK_CHARINK% RK_RING=%RK_RING% RK_COLOUR=%RK_COLOUR% RK_HEADRAMP=%RK_HEADRAMP% RK_SKYPAL=%RK_SKYPAL% RK_GROUNDSAT=%RK_GROUNDSAT% RK_SAT=%RK_SAT% RK_HEADK=%RK_HEADK% RK_TOPAMT=%RK_TOPAMT% RK_DESAT_LO=%RK_DESAT_LO% RK_DESAT_HI=%RK_DESAT_HI% >> %LOG%
set "RK_SLAB=1" & set "RK_PAINTSKY=1" & set "RK_NOPROPINK=1" & set "RK_CHARINK=1" & set "RK_RING=0" & set "RK_COLOUR=1" & set "RK_HEADRAMP=1" & set "RK_SKYPAL=day" & set "RK_GROUNDSAT=0.55" & set "RK_SAT=0.98" & set "RK_HEADK=0.15" & set "RK_TOPAMT=0.12" & set "RK_DESAT_LO=0.0" & set "RK_DESAT_HI=0.02" & "%B%" -b D:\AI\MVP-render\rvk3\rvk4d_out15.blend --threads 8 --python-expr "import bpy; [setattr(n,'mute',True) for s in bpy.data.scenes if s.node_tree for n in s.node_tree.nodes if n.type=='OUTPUT_FILE']" --python %K%\rickify.py -- %W%\out21 auto9 50 48 both > %W%\rickify21.log 2>&1
echo %date% %time% RICKIFY_END >> %LOG%
echo %date% %time% KIT_END >> %LOG%
echo %date% %time% %JOB% done > D:\AI\MVP-render\GPU_FREE_%JOB%.txt
findstr /C:"RK_ENV {" %W%\rickify21.log >> %LOG% 2>&1 || (echo %date% %time% GATE_FAIL no RK_ENV line >> %LOG% & exit /b 2)
findstr /C:"'prop_ink_hidden', 0)" %W%\rickify21.log > nul && (echo %date% %time% GATE_FAIL prop_ink_hidden 0 >> %LOG% & exit /b 3)
findstr /C:"prop_ink_hidden" %W%\rickify21.log > nul || (echo %date% %time% GATE_FAIL no prop_ink_hidden entry >> %LOG% & exit /b 4)
findstr /C:"'charink_ring_nodes', 0)" %W%\rickify21.log > nul && (echo %date% %time% GATE_FAIL charink_ring_nodes 0 >> %LOG% & exit /b 5)
findstr /C:"'charink_card_mats', 0)" %W%\rickify21.log > nul && (echo %date% %time% GATE_FAIL charink_card_mats 0 >> %LOG% & exit /b 6)
findstr /C:"charink_card_mats" %W%\rickify21.log > nul || (echo %date% %time% GATE_FAIL no charink entry >> %LOG% & exit /b 7)
findstr /C:"'cool_fill'" %W%\rickify21.log > nul || (echo %date% %time% GATE_FAIL no cool_fill >> %LOG% & exit /b 8)
findstr /C:"'charink_emit_nodes', 0)" %W%\rickify21.log > nul && (echo %date% %time% GATE_FAIL charink_emit_nodes 0 >> %LOG% & exit /b 9)
findstr /C:"charink_emit_nodes" %W%\rickify21.log > nul || (echo %date% %time% GATE_FAIL no charink_emit_nodes entry >> %LOG% & exit /b 10)
findstr /C:"'headramp_mats', 0)" %W%\rickify21.log > nul && (echo %date% %time% GATE_FAIL headramp_mats 0 >> %LOG% & exit /b 11)
findstr /C:"headramp_mats" %W%\rickify21.log > nul || (echo %date% %time% GATE_FAIL no headramp_mats entry >> %LOG% & exit /b 12)
echo %date% %time% GATE_OK >> %LOG%
rem push results (our own renders only; public repo: never Rick frames)
cd /d %W%\wt21
if not exist gap-audit\results\gapkit21 mkdir gap-audit\results\gapkit21
copy /y %W%\out21\*.png gap-audit\results\gapkit21\ >> %LOG% 2>&1
dir %W%\out21 > gap-audit\results\gapkit21\out_listing.txt
copy /y %W%\rickify21.log gap-audit\results\gapkit21\ >> %LOG% 2>&1
copy /y %LOG% gap-audit\results\gapkit21\ >> %LOG% 2>&1
"%G%" add gap-audit/results/gapkit21 >> %LOG% 2>&1
"%G%" commit -m "gapkit21: rickify v20 on rvk4d_out15 thin outlines (ring 0, head k 0.15, top 0.12, desat 0-0.02) before/after on rvk4c" >> %LOG% 2>&1
for /L %%i in (1,1,4) do ("%G%" pull --rebase origin claude/project-thread-tkrtgf >> %LOG% 2>&1 & "%G%" push origin HEAD:claude/project-thread-tkrtgf >> %LOG% 2>&1 && goto pushed) & timeout /t 20 /nobreak > nul
:pushed
if not exist D:\AI\mvp-bridge\work\ours\gapkit21 mkdir D:\AI\mvp-bridge\work\ours\gapkit21
copy /y %W%\out21\*.png D:\AI\mvp-bridge\work\ours\gapkit21\ >> %LOG% 2>&1
echo %date% %time% CHAIN_DONE >> %LOG%
