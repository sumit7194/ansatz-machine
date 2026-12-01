#!/bin/zsh
# Near-Kerr phase 0, stage B probes RERUN (NEARKERR_P0_REGISTRATION.md). nk_p0.sh's stage B read the worst node with
# awk '{print $3}', which is the literal word "j" in "worst node j 19 of n 22: ...", so every single-node probe and the
# gate-error estimate exited on int('j') (logged, rc 1). Stage A, the two engine gates and C2 ran correctly and are NOT
# rerun. This file repeats only the probe lines with the field fixed ($4), sequentially (1 core). Logs: probesB_*.log.
cd /Users/sumit/Github/conjecture_machine-nk || exit 1
P13=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
P14=/Users/sumit/Github/conjecture_machine/.venv/bin/python
L=data/nve/route1_check/nk/logs
seg() {
  if [[ $1 == S1 ]]; then echo "NVE_SPIN=3/10 R1_R0=1.1492 R1_KC=3/1280 R1_HALF=1/1280 R1_FLOATS=route1_floats_prod_3_10.json N=22"
  else echo "NVE_SPIN=9/10 R1_R0=1.2639 R1_KC=3/320 R1_HALF=1/320 R1_FLOATS=route1_floats_prod_9_10.json N=20"; fi
}
echo "$(date '+%F %T') stage B probes rerun start (HEAD $(git rev-parse --short HEAD))" >> $L/p0.log
for s in S1 S2; do
  eval "$(seg $s | tr ' ' '\n' | grep '^N=')"
  st=$(env ${=$(seg $s)} R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel NK_NT=70 NK_NW=190 ${=P13} -I scripts/nk_v6.py stamp | awk '{print $2}')
  nodef=data/nve/eps/route1_seg_nodes_$st.jsonl
  w=$(env ${=$(seg $s)} R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel NK_NT=70 NK_NW=190 ${=P13} -I scripts/nk_probe.py worst $nodef $N | tee -a $L/probesB_$s.log | awk '{print $4}')
  [[ $w == <-> ]] || { echo "worst node index not an integer: '$w'" >> $L/probesB_$s.log; continue; }
  for nt nw in 70 190 100 190 70 40 140 40 140 190 140 250; do
    env ${=$(seg $s)} R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel NK_NT=$nt NK_NW=$nw ${=P13} -I scripts/nk_probe.py node $w $N >> $L/probesB_$s.log 2>&1 || echo "probe NT $nt NW $nw rc $? (refused or errored)" >> $L/probesB_$s.log
  done
  env ${=$(seg $s)} ${=P14} -I -u scripts/nk_probe.py gateerr x $w $N >> $L/probesB_$s.log 2>&1 || echo "gateerr rc $?" >> $L/probesB_$s.log
done
echo "$(date '+%F %T') stage B probes rerun done; P0B_DONE" >> $L/p0.log
