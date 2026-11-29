#!/bin/zsh
# Addendum B2-2 (C2_B2FIX_REGISTRATION.md): the AIR lane (copy of air/c2m_prod_b22.sh with Air paths) of the E1-E27 rerun (the old D1-D27 with the self-test step
# scaled to the distance from 30/7). Lane M runs the two self-test controls first (the old step must FAIL at E8; the
# scaled step must PASS at P3), then its segments of C2_B2FIX2_MANIFEST.txt in order, one at a time. Before each
# segment it checks STOP_LANE; after each, a constructor refusal ("k outside (0, 30/7]") or any Traceback beyond M4's
# planted one STOPS the lane (item 4). Run under air/v7_job.sh (pause-only guard, nice 10).
#   usage: c2m_lane_air_b22.sh A   (under air/b2air/job_air.sh)
cd $HOME/GitHub/ansatz-air-b2fix || exit 1
LANE=$1
P13=$HOME/GitHub/ansatz-air-b2fix/.venv313/bin/python
L=data/nve/route1_check/v7
MAN=data/nve/route1_check/C2_B2FIX2_MANIFEST.txt
echo "$(date '+%F %T') lane $LANE (Air): split = Mac lane M (E1 E3 ... E27), Air lane A (E2 E4 ... E26)"
if [[ $LANE == M ]]; then
  run_ctl() { env C2M_LABEL=CTL BOX=P2 NVE_SPIN=3/5 R1_R0=1.35 R1_KC=$2 R1_HALF=$3 R1_FLOATS=route1_floats_v7B_3_5.json \
              R1_RHOS=4 R1_MODE=F R1_TOLMODE=rel B22_OLDSTEP=$1 $P13 -I -u scripts/c2m_selftest_ctl.py < /dev/null; }
  run_ctl 1 15359979/3584000 1/512000 >> $L/b22_ctl.log 2>&1; r1=$?
  run_ctl 0 59979/14000 1/2000 >> $L/b22_ctl.log 2>&1; r2=$?
  echo "$(date '+%F %T') controls: old step at E8 rc $r1 (must be 3), scaled step at P3 rc $r2 (must be 0)"
  if [[ $r1 -ne 3 || $r2 -ne 0 ]]; then echo "$(date '+%F %T') B22 CONTROLS NOT AS REQUIRED: the lane stops"; exit 5; fi
fi
while read ln lbl kc half; do
  [[ $ln == $LANE ]] || continue
  if [[ -e STOP_LANE ]]; then echo "$(date '+%F %T') lane $LANE: STOP_LANE present, stopping before $lbl"; break; fi
  echo "$(date '+%F %T') lane $LANE: start $lbl ($kc, half $half)"
  data/nve/route1_check/air/b2air/c2m_segment_air.sh $lbl $kc $half < /dev/null >> $L/c2m_$lbl.log 2>&1
  echo "$(date '+%F %T') lane $LANE: $lbl exited rc $?"
  nt=$(grep -c "Traceback" $L/c2m_$lbl.log); nm=$(grep -c "=== control M4" $L/c2m_$lbl.log)
  if grep -q "k outside (0, 30/7\]" $L/c2m_$lbl.log || [[ $nt -gt $nm ]]; then
    echo "$(date '+%F %T') lane $LANE: refusal or unexpected Traceback in $lbl: the lane STOPS (B2-2 item 4)"; break
  fi
done < $MAN
echo "$(date '+%F %T') lane $LANE: C2M_PROD_LANE_DONE"
