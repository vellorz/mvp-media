cd /root/work
for v in 03_7xS87iActkU 12_0m6G8pDtzNs 04_Mz72MuPgnGY 10_GM9UKnZ6JFw 14_VS1Z_Q-Klt8 22_i4hYq1oSXTg 24_aD73kaL_PtY; do
  rea-video decompose src/$v.mp4 --no-vlm --lang en -o out/$v > out/$v.log 2>&1 || echo "FAIL $v"
  echo "done $v"
done
echo REA_DONE
