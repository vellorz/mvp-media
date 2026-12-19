cd /root/work
VS="03_7xS87iActkU 12_0m6G8pDtzNs 04_Mz72MuPgnGY 10_GM9UKnZ6JFw 14_VS1Z_Q-Klt8 22_i4hYq1oSXTg 24_aD73kaL_PtY"
for v in $VS; do python3 tools/sheets2.py $v/frames-540 $v/sheets; done
for v in $VS; do python3 tools/transitions.py src/$v.mp4 joins/$v.auto.csv; done
for v in $VS; do python3 tools/camA.py src/$v.mp4 $v/camA.csv; done
for v in $VS; do python3 tools/camB.py src/$v.mp4 $v/camB.csv; done
for v in $VS; do python3 tools/metrics.py src/$v.mp4 $v/metrics.csv; done
echo MECH_DONE
