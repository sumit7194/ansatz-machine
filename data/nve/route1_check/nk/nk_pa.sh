#!/bin/zsh
# Near-Kerr phase 1, pilot P-a (NEARKERR_P1_REGISTRATION.md §3; DIAGNOSTIC, certifies nothing), 1 core, sequential:
#   1. the floats entry of the bottom segment's k_c through the guarded wrapper (nk_floats.py), into P-a's own file;
#   2. the worst-node probe (the lower end) at NT 140, NW 250, then NW 300.
# Records in data/nve/route1_check/nk/pa/, which must not exist yet (never resumes). Runs in the checkout holding it.
cd "${0:A:h}/../../../.." || exit 1
D=data/nve/route1_check/nk/pa
if [[ -e $D ]]; then echo "REFUSE: $D exists (P-a never resumes)"; exit 3; fi
mkdir -p $D
export PY313=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
export PY314=/Users/sumit/Github/conjecture_machine/.venv/bin/python
FL=$(pwd)/$D/pa_floats.json
SEG=(NVE_SPIN=9/10 R1_R0=1.2639 R1_KC=3/20480 R1_HALF=1/20480 R1_FLOATS=$FL R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel)
L=$D/pa.log
echo "P-a in $(pwd) at $(git rev-parse --short HEAD); $(date '+%F %T')" > $L
env $SEG ${=PY314} -I -u scripts/nk_floats.py 3/20480 >> $L 2>&1; rc=$?
echo "floats rc $rc" >> $L
if [[ $rc != 0 ]]; then echo "rc $rc; PA_DONE" >> $L; exit $rc; fi
for nw in 250 300; do
  env $SEG NK_NT=140 NK_NW=$nw ${=PY313} -I -u scripts/nk_pa.py $D/pa.jsonl >> $L 2>&1
  echo "probe NW $nw rc $?" >> $L
done
echo "rc 0; PA_DONE" >> $L
