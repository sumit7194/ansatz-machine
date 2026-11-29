#!/bin/zsh
# C2-AN item 1 at spin 3/10 (C2_AN_REGISTRATION.md, addendum C2-AN-4): the controls K1, K1c, K2, K3, then the chain.
# One process at a time, under c2an_job_air.sh (nice 15, pause-only guard); footprint every 600 s by fp_c2an.sh.
cd ~/GitHub/ansatz-air-c2an || exit 1
export NVE_SPIN=3/10 R1_R0=1.1492
./fp_c2an.sh c2an_3_10 $$ &
for c in K1 K1c K2 K3 run; do
  echo "=== C2-AN 3/10 $c $(date '+%F %T')"
  .venv313/bin/python -I -u scripts/_nve_c2an.py $c
  echo "=== C2-AN 3/10 $c rc $? $(date '+%F %T')"
done
