cd /root/work/scratch_camera6/real
for T in s1 s2; do
for v in 03_7xS87iActkU 04_Mz72MuPgnGY 10_GM9UKnZ6JFw 12_0m6G8pDtzNs 14_VS1Z_Q-Klt8 22_i4hYq1oSXTg 24_aD73kaL_PtY; do
  nice -n 19 python3 /root/work/tools6/cam6_$T.py /root/work/src/$v.mp4 ${v}_moves.json ${v}_$T.json > ${v}_$T.log 2>&1
done; done
echo REAL DONE
touch /root/work/scratch_camera6/known/GO2
