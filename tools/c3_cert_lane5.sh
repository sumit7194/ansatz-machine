#!/bin/zsh
# The k^3 certificate, REGISTERED RUN, AFTER CERT_PLAN AMENDMENT A4 (the Bridge's ruling 2026-12-03, after the diff read):
# the same sequence as tools/c3_cert_lane.sh, into data/nve/fable_c3/run5/ (the earlier runs stay), preceded by the tests of
# the fixes (selftest_npb, selftest_ivconv, selftest_a3 must PASS, and FAIL under each revert) and the exact series check. One lane,
# 1 core, through the gate. Order: CONTROLS FIRST, then the main runs. If any control does not refuse as registered,
# the lane STOPS before the main runs (ALARM). Full resolution: 4,000 circle boxes, lasso pieces 0.002, NZ 32, K = 8.
cd "${0:A:h}/.." || exit 1
unset -m 'C3_*' 'EPS_*' 'C2_*' 'NVE_*' 'R1_*'
PY313=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
PY314=/Users/sumit/Github/conjecture_machine/.venv/bin/python
D=data/nve/fable_c3/run5
mkdir -p $D
L=$D/cert_lane.log
export C3_RUNDIR=$PWD/$D
note() { echo "$(date '+%F %T') $*" >> $L }
note "START at HEAD $(git rev-parse HEAD); sha256 $(shasum -a 256 scripts/_nve_c3_certify.py scripts/fable_c3_zero227.py scripts/fable_c3_bound.py scripts/c3_controls_verdict.py tools/c3_cert_lane5.sh tools/nk_niced_gate.sh scripts/c3_selftest_sites.py scripts/_nve_spin_scan.py scripts/fable_c3_engine.py data/nve/fable_c3/formula.jsonl data/nve/fable_c3/bound_9_10.json data/nve/fable_c3/bound_3_10.json data/nve/fable_c3/engine_9_10.jsonl data/nve/fable_c3/engine_3_10.jsonl data/nve/fable_c3/engine_227_250.jsonl paper/checks/flint_series_check.py paper/checks/c3_algebra_check.py | awk '{printf "%s=%s ", $2, $1}')"
cert() {   # spin R0 u0 plant target outname
  note "cert $1 plant '${4:-none}' start"; rm -f $D/$6.json
  C3_REG=1 NVE_SPIN=$1 C3_R0=$2 C3_U0=$3 C3_PLANT=$4 C3_TARGET=$5 C3_MODE=run C3_NC=4000 C3_HL=0.002 C3_OUT=$D/$6.json \
    ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/$6.out 2>&1
  local rcc=$?
  note "cert $1 plant '${4:-none}' rc $rcc"
  if (( rcc != 0 )); then note "ALARM: a certificate exited with rc $rcc; nothing else run"; note "LANE_DONE ALARM"; exit 3; fi
}
# module hashes (A3 item 5)
NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 C3_MODE=modhash ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/modhash.out 2>&1; note "modhash rc $?: $(tr -d '\n' < $D/modhash.out)"
# (-1) the tests of the fixes and their reverts
NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 C3_MODE=selftest_npb ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/selftest_npb.out 2>&1; r1=$?
NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 C3_MODE=selftest_npb C3_REVERT=nPb_unscaled ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/selftest_npb_revert.out 2>&1; r2=$?
note "selftest_npb rc $r1 (must be 0); under revert rc $r2 (must be 1)"
if (( r1 != 0 || r2 != 1 )); then note "ALARM: the test of the fix does not behave; nothing else run"; note "LANE_DONE ALARM"; exit 3; fi
NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 C3_MODE=selftest_ivconv ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/selftest_ivconv.out 2>&1; r3=$?
NVE_SPIN=3/10 C3_R0=1.1492 C3_U0=0.7 C3_MODE=selftest_ivconv ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/selftest_ivconv_3_10.out 2>&1; r4=$?
NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 C3_MODE=selftest_ivconv C3_REVERT=iv_to_acb ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/selftest_ivconv_revert.out 2>&1; r5=$?
note "selftest_ivconv rc 9/10 $r3, 3/10 $r4 (must be 0); under revert rc $r5 (must be 1)"
if (( r3 != 0 || r4 != 0 || r5 != 1 )); then note "ALARM: the test of A2 does not behave; nothing else run"; note "LANE_DONE ALARM"; exit 3; fi
bad=0
a3() { NVE_SPIN=$1 C3_R0=$2 C3_U0=$3 C3_MODE=selftest_a3 C3_REVERT=$4 ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/selftest_a3_$5.out 2>&1; rc=$?; note "selftest_a3 $1 revert '${4:-none}' rc $rc" }
a3 9/10 1.2639 -0.4 "" 9_10; (( rc == 0 )) || bad=1
a3 3/10 1.1492 0.7 "" 3_10; (( rc == 0 )) || bad=1
for rv in iv_harden upfloat walkK closure_sign finite envpin strip winding; do
  a3 9/10 1.2639 -0.4 $rv revert_$rv; (( rc == 1 )) || bad=1
  python3 -I -c "import json,sys; t=json.load(open(sys.argv[1]))['tests']; sys.exit(0 if [k for k in t if not t[k]] == [sys.argv[2]] else 1)" $D/selftest_a3_revert_$rv.out $rv || bad=1
done
${=PY313} -I -u paper/checks/flint_series_check.py > $D/flint_series_check.out 2>&1; rc=$?; note "flint_series_check rc $rc"; (( rc == 0 )) || bad=1
${=PY314} -I -u paper/checks/c3_algebra_check.py > $D/c3_algebra_check.out 2>&1; rc=$?; note "c3_algebra_check rc $rc"; (( rc == 0 )) || bad=1
NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 ${=PY313} -I -u scripts/c3_selftest_sites.py > $D/selftest_sites.out 2>&1; rc=$?; note "selftest_sites rc $rc"; (( rc == 0 )) || bad=1
if (( bad != 0 )); then note "ALARM: a test of A3 or A4 does not behave; nothing else run"; note "LANE_DONE ALARM"; exit 3; fi
# (0) K2 locator and the 227/250 matching constants
note "K2 locator start"; NVE_SPIN=227/250 ${=PY314} -I -u scripts/fable_c3_zero227.py > $D/zero_227_250.out 2>&1; note "K2 locator rc $?"
cp data/nve/fable_c3/formula.jsonl data/nve/fable_c3/engine_227_250.jsonl $D/      # inputs of the float constants script
note "227/250 constants start"; C3_DATA=$PWD/$D NVE_SPIN=227/250 C3_R0=1.3 C3_U0=-0.4 C3_NK=256 ${=PY314} -I -u scripts/fable_c3_bound.py > $D/bound_227_250.out 2>&1; note "227/250 constants rc $?"
# (1) K1 even at 9/10 and 3/10
cert 9/10 1.2639 -0.4 even 1/80 cert_9_10_even
cert 3/10 1.1492 0.7 even 1/320 cert_3_10_even
# (2) K4 s1flip, K5 homplant, branchflip at 9/10
cert 9/10 1.2639 -0.4 s1flip 1/80 cert_9_10_s1flip
cert 9/10 1.2639 -0.4 homplant 1/80 cert_9_10_homplant
cert 9/10 1.2639 -0.4 branchflip 1/80 cert_9_10_branchflip
cert 9/10 1.2639 -0.4 epsbranch 1/80 cert_9_10_epsbranch
cert 9/10 1.2639 -0.4 epsbranch0 1/80 cert_9_10_epsbranch0
# (3) K2 at 227/250
cert 227/250 1.3 -0.4 "" 1/80 cert_227_250
# the control gate
${=PY313} -I scripts/c3_controls_verdict.py controls > $D/controls_verdict.out 2>&1
rc=$?
if [[ $rc != 0 ]]; then note "ALARM: a control did not refuse as registered (controls_verdict.json); main runs NOT started"; note "LANE_DONE ALARM"; exit 3; fi
note "controls all refused as registered"
# (4) the main runs, K3 inside each; then K6
C3_MAIN=1 cert 9/10 1.2639 -0.4 "" 1/80 cert_9_10
C3_MAIN=1 cert 3/10 1.1492 0.7 "" 1/320 cert_3_10
${=PY313} -I scripts/c3_controls_verdict.py k6 > $D/k6.out 2>&1
note "K6 rc $?"
note "LANE_DONE"
