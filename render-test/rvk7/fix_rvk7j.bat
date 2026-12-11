@echo off
rem v6 resume (Dec 11): fix the 4 day-gate fails on the kept rvk7j_day.blend, then run chain_rvk7j.bat (it jumps to :render -> nofs, CLIPGATE, render, encode, push).
rem S06 hand JUMPs: handsmooth TOL .025 (motion 7vfm7p aa8ccc0). S08/S11 head BOB: headpass HP_MODE=fit (faces ygfz4h 04a79ed8), run LAST.
set B=D:\AI\MVP-render\blender-4.2.23-windows-x64\blender.exe
set W=D:\AI\MVP-render\rvk7
set S=%W%\wt\render-test\rvk7
set LOG=%W%\chain_7j.log
set D=%W%\rvk7j_day.blend
cd /d %W%
echo %date% %time% FIX7J_START >> %LOG%
nvidia-smi --query-gpu=power.limit --format=csv >> %LOG% 2>&1
if not exist %D%.prefix7j copy /y %D% %D%.prefix7j >> %LOG% 2>&1
"%B%" -b %D% -P %S%\handsmooth.py -- %D% >> %LOG% 2>&1
set HP_MODE=fit
"%B%" -b %D% -P %S%\headpass.py -- %D% >> %LOG% 2>&1
set HP_MODE=
"%B%" -b %D% -P %S%\clipgate.py -- %W%\gate_7j_day_fix.json S04 S06 S07 S08 S11 >> %LOG% 2>&1
echo %date% %time% FIX7J_END >> %LOG%
call %S%\chain_rvk7j.bat
