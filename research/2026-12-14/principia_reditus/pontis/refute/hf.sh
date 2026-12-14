for cfg in "2 0.3 0" "2 0.3 1" "2 1 0" "2 1 1" "3 0.3 0" "5 1 0" "5 1 1" "2 0.01 0" "2 0.01 1"; do
 for k in 2560 10240 40960; do
  for np in 250 500; do nice -n 10 ./tau $cfg $k $np; done
 done
done
