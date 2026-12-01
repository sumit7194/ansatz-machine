#!/bin/zsh
# Near-Kerr phase 0 runner (NEARKERR_P0_REGISTRATION.md). Stage A: R70 and R140 verdicts for S1 and S2 (4 in parallel).
# Stage B: single-node probes (N100, C3 at NW 40, the Laurent share at NW 250), C2 (region-B must-shrink), the
# region-A engine gate on each R140 node file, and the gate-error estimate at the worst node. Logs in nk/logs/.
cd /Users/sumit/Github/conjecture_machine-nk || exit 1
P13=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
P14=/Users/sumit/Github/conjecture_machine/.venv/bin/python
L=data/nve/route1_check/nk/logs; mkdir -p $L
seg() {   # seg S1|S2 -> the production environment of that segment
  if [[ $1 == S1 ]]; then echo "NVE_SPIN=3/10 R1_R0=1.1492 R1_KC=3/1280 R1_HALF=1/1280 R1_FLOATS=route1_floats_prod_3_10.json N=22"
  else echo "NVE_SPIN=9/10 R1_R0=1.2639 R1_KC=3/320 R1_HALF=1/320 R1_FLOATS=route1_floats_prod_9_10.json N=20"; fi
}
run_v() {   # run_v S NT: prove then verdict at Taylor order NT (NW 190)
  local s=$1 nt=$2
  env ${=$(seg $s)} R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel NK_NT=$nt NK_NW=190 ${=P13} -I -u scripts/nk_v6.py prove > $L/R${nt}_$s.log 2>&1
  echo "prove rc $?" >> $L/R${nt}_$s.log
  env ${=$(seg $s)} R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel NK_NT=$nt NK_NW=190 ${=P13} -I -u scripts/nk_v6.py verdict >> $L/R${nt}_$s.log 2>&1
  echo "verdict rc $?" >> $L/R${nt}_$s.log
}
echo "$(date '+%F %T') stage A start (HEAD $(git rev-parse --short HEAD))" >> $L/p0.log
run_v S1 70 & run_v S2 70 & run_v S1 140 & run_v S2 140 & wait
echo "$(date '+%F %T') stage A done" >> $L/p0.log
for s in S1 S2; do
  eval "$(seg $s | tr ' ' '\n' | grep '^N=')"
  st=$(env ${=$(seg $s)} R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel NK_NT=70 NK_NW=190 ${=P13} -I scripts/nk_v6.py stamp | awk '{print $2}')
  nodef=data/nve/eps/route1_seg_nodes_$st.jsonl
  w=$(env ${=$(seg $s)} R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel NK_NT=70 NK_NW=190 ${=P13} -I scripts/nk_probe.py worst $nodef $N | tee -a $L/probes_$s.log | awk '{print $3}')
  for spec in "100 190" "70 40" "140 40" "140 250"; do
    set -- ${=spec}
    env ${=$(seg $s)} R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel NK_NT=$1 NK_NW=$2 ${=P13} -I scripts/nk_probe.py node $w $N >> $L/probes_$s.log 2>&1 || echo "probe NT $1 NW $2 rc $? (refused or errored)" >> $L/probes_$s.log
  done
  st140=$(env ${=$(seg $s)} R1_RHOS=4 R1_MODE=Fk2 R1_TOLMODE=rel NK_NT=140 NK_NW=190 ${=P13} -I scripts/nk_v6.py stamp | awk '{print $2 " " $1}')
  set -- ${=st140}
  env ${=$(seg $s)} NODES=data/nve/eps/route1_seg_nodes_$1.jsonl FLOATS=data/nve/eps/$(seg $s | tr ' ' '\n' | grep R1_FLOATS | cut -d= -f2) \
      OUTJ=data/nve/route1_check/nk/gate_R140_$s.jsonl R1_CODE=$2 ${=P14} -I -u scripts/_nve_route1_engine_gate.py > $L/gate_R140_$s.log 2>&1
  echo "gate rc $?" >> $L/gate_R140_$s.log
  env ${=$(seg $s)} ${=P14} -I -u scripts/nk_probe.py gateerr x $w $N >> $L/probes_$s.log 2>&1
done
# C2, must-shrink: region-B E19 L0_0 at NT 70 and 140 (B2-4's probe, unchanged)
env M1HP_COVER=data/nve/route1_check/c2/c2m_E19_cover.json C2M_LABEL=E19 BOX=P2 NVE_SPIN=3/5 R1_R0=1.35 \
    R1_KC=31457279979/7340032000 R1_HALF=1/1048576000 R1_FLOATS=route1_floats_v7B_3_5.json R1_RHOS=4 R1_MODE=F R1_TOLMODE=rel \
    sh -c "for nt in 70 140; do ${P13} -I -u data/nve/route1_check/m1hp/diag/m1_radius_probe.py 256 \$nt; done" > $L/C2_must_shrink.log 2>&1
echo "$(date '+%F %T') stage B done; P0_DONE" >> $L/p0.log
