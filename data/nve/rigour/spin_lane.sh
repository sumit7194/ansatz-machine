#!/bin/zsh
# One spin, one core: Statement A (fix 1), then the end sliver (fix 2); registered parameters unchanged.
#   usage: spin_lane.sh 3/10|3/5|4/5|9/10      (refuses unless controls.sh printed ALL CONTROLS EXACT: YES)
cd /Users/sumit/Github/conjecture_machine-rigour || exit 1
PY=/Users/sumit/Github/conjecture_machine/.venv/bin/python
sp=$1; u=${sp/\//_}
if ! grep -q "ALL CONTROLS EXACT: YES" data/nve/rigour/logs/controls.log; then echo "controls not passed: refusing"; exit 9; fi
echo "$(date '+%F %T') eps $sp start at $(git rev-parse --short HEAD)"
env NVE_SPIN=$sp EPS_TAG=_r2 $PY -u scripts/_nve_eps_certify.py > data/nve/eps/eps_${u}_r2.out 2>&1
echo "$(date '+%F %T') eps $sp exited rc $?"
echo "$(date '+%F %T') sliver $sp start"
case $sp in
  3/5)  env $PY -u data/nve/t48b_fixed/sliver_closure_iv_fixed.py > data/nve/t48b_fixed/out_fixed_r2.txt 2>&1 ;;
  3/10) env T48_GEO=data/nve/t48b_spin/geo_3_10.json $PY -u data/nve/t48b_s4/sliver_s4.py > data/nve/t48b_s4/out_3_10_r2.txt 2>&1 ;;
  *)    env T48_GEO=data/nve/t48b_spin/geo_$u.json $PY -u data/nve/t48b_spin/sliver_spin.py > data/nve/t48b_spin/out_${u}_r2.txt 2>&1 ;;
esac
echo "$(date '+%F %T') sliver $sp exited rc $?"
echo "LANE_DONE $sp"
