#!/bin/zsh
# Addendum B2-3: the two must-fail plants (on E1's segment) and the two real-case replays (U28 cells, one per path),
# in the b23 worktree, outside both production trees. usage: b23_run_ctl.sh TAG   (TAG names this run in the log)
cd /Users/sumit/Github/conjecture_machine-b23 || exit 1
P13=/Users/sumit/Github/conjecture_machine-b23/.venv313/bin/python
L=data/nve/route1_check/v7/b23_ctl.log
mkdir -p data/nve/route1_check/v7 data/nve/route1_check/c2
SEG=(BOX=P2 NVE_SPIN=3/5 R1_R0=1.35 R1_FLOATS=route1_floats_v7B_3_5.json R1_RHOS=4 R1_MODE=F R1_TOLMODE=rel)
echo "=== B2-3 controls [$1] at $(git rev-parse --short HEAD) $(date '+%F %T')" >> $L
one() {  # name required-rc kc half args...
  local nm=$1 req=$2 kc=$3 half=$4; shift 4
  env C2M_LABEL=B23 $SEG R1_KC=$kc R1_HALF=$half ${=P13} -I -u scripts/c2m_initial_ctl.py "$@" >> $L 2>&1
  local rc=$?
  echo "$(date '+%F %T') control $nm: rc $rc (required $req)" >> $L
}
E1KC=119979/28000; E1H=1/4000; U28KC=59911/14000; U28H=61/14000
one plant-R_INF 0 $E1KC $E1H plant R_INF
one plant-START_NF 0 $E1KC $E1H plant START_NF
# P1 is not reproducible under b2fix (baseline): the harness reports FAIL (= not refused, exit 3), and its line must
# show rc 0 with no Traceback, the same as the baseline record
one replay-P1-U28-L0_11 3 $U28KC $U28H replay L0_11 RPL$1
one replay-P2-U28-L0_21 0 $U28KC $U28H replay L0_21 RPL$1
echo "=== end [$1]" >> $L
