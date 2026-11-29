#!/bin/zsh
# Rigour fixes 1 and 2: the must-behave controls, exact exit codes AND exact messages (Amendment 1). Any mismatch ->
# ALL CONTROLS EXACT: NO, and spin_lane.sh refuses to run (stop rule: any control fails -> halt; no number is updated).
cd /Users/sumit/Github/conjecture_machine-rigour || exit 1
PY=/Users/sumit/Github/conjecture_machine/.venv/bin/python
O=data/nve/rigour/ctl
mkdir -p $O
echo "=== rigour controls at $(git rev-parse --short HEAD) $(date '+%F %T')"
fails=0
ctl() {   # name required_rc required_message env-assignments... then the python script and args
  local nm=$1 req=$2 msg=$3; shift 3
  env "$@" > $O/$nm.out 2>&1
  local rc=$?
  local found=NO
  grep -qF -- "$msg" $O/$nm.out && found=YES
  echo "$(date '+%F %T') control $nm: rc $rc (required $req); message [$msg] found $found"
  if [[ $rc != $req || $found != YES ]]; then
    fails=1; echo "CONTROL NOT AS REQUIRED: $nm"; tail -5 $O/$nm.out
  fi
}
EPS=scripts/_nve_eps_certify.py
ctl refuse 0 "VERDICT spin 3/5: NO r" NVE_SPIN=3/5 EPS_REFUSE=1 EPS_TAG=_r2ctl $PY -u $EPS
ctl branch 6 "GATE FAILED (branch certificate: vertex" NVE_SPIN=3/5 EPS_PLANT=branch EPS_TAG=_r2ctl $PY -u $EPS
ctl branch0 6 "GATE FAILED (branch certificate: the first branch at b is not pinned" NVE_SPIN=3/5 EPS_PLANT=branch0 EPS_TAG=_r2ctl $PY -u $EPS
ctl inward 7 "GATE FAILED (inward check: the circle remainder and its independent recomputation are disjoint" NVE_SPIN=3/5 EPS_PLANT=inward EPS_TAG=_r2ctl $PY -u $EPS
ctl jump6 0 "CONTROL jump6:" NVE_CTL=1 $PY -u data/nve/t48b_fixed/sliver_jump_ctl.py jump6
if ! grep -q "PASS" $O/jump6.out; then fails=1; echo "CONTROL NOT AS REQUIRED: jump6 (no PASS)"; fi
ctl jump15 0 "CONTROL jump15: refused as required (Defect too large" NVE_CTL=1 $PY -u data/nve/t48b_fixed/sliver_jump_ctl.py jump15
echo "ALL CONTROLS EXACT: $([[ $fails -eq 0 ]] && echo YES || echo NO)"
