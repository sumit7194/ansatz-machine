#!/bin/zsh
# Addendum B2-5 copy of c2m_prod_b22.sh: resumes lane M FROM a label (E25), with air/c2m_segment_b25.sh.
# Addendum B2-2 (C2_B2FIX_REGISTRATION.md): the Mac lane of the E1-E27 rerun (the old D1-D27 with the self-test step
# scaled to the distance from 30/7). Lane M runs the two self-test controls first (the old step must FAIL at E8; the
# scaled step must PASS at P3), then its segments of C2_B2FIX2_MANIFEST.txt in order, one at a time. Before each
# segment it checks STOP_LANE; after each, a constructor refusal ("k outside (0, 30/7]") or any Traceback beyond M4's
# planted one STOPS the lane (item 4). Run under air/v7_job.sh (pause-only guard, nice 10).
#   usage: c2m_prod_b22.sh M
cd /Users/sumit/Github/conjecture_machine-b2fix || exit 1
LANE=$1; FROM=$2; STARTED=
[[ -n $FROM ]] || { echo "usage: c2m_prod_b25.sh LANE FROM_LABEL"; exit 1; }
P13=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
L=data/nve/route1_check/v7
MAN=data/nve/route1_check/C2_B2FIX2_MANIFEST.txt
echo "$(date '+%F %T') lane $LANE (Mac): split = Mac lane M (E1 E3 ... E27), Air lane A (E2 E4 ... E26)"
if [[ $LANE == M ]]; then
  # amendment 1: every control must give its EXACT exit code (3 = self-test FAIL, 0 = PASS; anything else, e.g. a
  # crash's 1, is not a pass of a must-fail).
  E8KC=15359979/3584000; E8H=1/512000; E27KC=8053063679979/1879048192000; E27H=1/268435456000
  run_ctl() { env C2M_LABEL=CTL BOX=P2 NVE_SPIN=3/5 R1_R0=1.35 R1_KC=$3 R1_HALF=$4 R1_FLOATS=route1_floats_v7B_3_5.json \
              R1_RHOS=4 R1_MODE=F R1_TOLMODE=rel B22_OLDSTEP=$1 B22_PLANT=$2 ${=P13} -I -u scripts/c2m_selftest_ctl.py < /dev/null \
              >> $L/b22_ctl.log 2>&1; echo $?; }
  fails=0
  for spec in "1 - $E8KC $E8H 3 old-step-E8" "0 - 59979/14000 1/2000 0 scaled-P3" "0 - $E27KC $E27H 0 scaled-E27" \
              "0 D0 $E8KC $E8H 3 plantD0-E8" "0 D0 $E27KC $E27H 3 plantD0-E27" "0 sup $E27KC $E27H 3 plantsup-E27" \
              "0 e2 $E8KC $E8H 3 plante2-E8"; do
    set -- ${=spec}; pl=$2; [[ $pl == - ]] && pl=""
    rc=$(run_ctl $1 "$pl" $3 $4)
    echo "$(date '+%F %T') control $6: rc $rc (required $5)"
    [[ $rc == $5 ]] || fails=1
  done
  if [[ $fails -ne 0 ]]; then echo "$(date '+%F %T') B22 CONTROLS NOT AS REQUIRED: the lane stops"; exit 5; fi
fi
while read ln lbl kc half; do
  [[ $ln == $LANE ]] || continue
  if [[ -z $STARTED ]]; then [[ $lbl == $FROM ]] && STARTED=1 || continue; fi     # B2-5: resume FROM a label
  if [[ -e STOP_LANE ]]; then echo "$(date '+%F %T') lane $LANE: STOP_LANE present, stopping before $lbl"; break; fi
  echo "$(date '+%F %T') lane $LANE: start $lbl ($kc, half $half)"
  data/nve/route1_check/air/c2m_segment_b25.sh $lbl $kc $half < /dev/null >> $L/c2m_$lbl.log 2>&1
  echo "$(date '+%F %T') lane $LANE: $lbl exited rc $?"
  if ! ${=P13} -I scripts/c2m_log_check.py $L/c2m_$lbl.log; then
    echo "$(date '+%F %T') lane $LANE: refusal or unexpected Traceback in $lbl: the lane STOPS (B2-2 item 4)"; break
  fi
done < $MAN
echo "$(date '+%F %T') lane $LANE: C2M_PROD_LANE_DONE"
