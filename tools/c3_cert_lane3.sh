#!/bin/zsh
# The k^3 certificate, REGISTERED RUN, AFTER CERT_PLAN AMENDMENT A2 (the Bridge's ruling 2026-12-03 ~13:00):
# the same sequence as tools/c3_cert_lane.sh, into data/nve/fable_c3/run3/ (both earlier runs stay), preceded by
# the tests of both fixes (selftest_npb and selftest_ivconv must PASS, and FAIL under their reverts). One lane,
# 1 core, through the gate. Order: CONTROLS FIRST, then the main runs. If any control does not refuse as registered,
# the lane STOPS before the main runs (ALARM). Full resolution: 4,000 circle boxes, lasso pieces 0.002, NZ 32, K = 8.
cd "${0:A:h}/.." || exit 1
PY313=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
PY314=/Users/sumit/Github/conjecture_machine/.venv/bin/python
D=data/nve/fable_c3/run3
mkdir -p $D
L=$D/cert_lane.log
export C3_RUNDIR=$PWD/$D
note() { echo "$(date '+%F %T') $*" >> $L }
note "START at HEAD $(git rev-parse HEAD); sha256 $(shasum -a 256 scripts/_nve_c3_certify.py scripts/fable_c3_zero227.py scripts/fable_c3_bound.py scripts/c3_controls_verdict.py tools/c3_cert_lane3.sh tools/nk_niced_gate.sh | awk '{printf "%s=%s ", $2, $1}')"
cert() {   # spin R0 u0 plant target outname
  note "cert $1 plant '${4:-none}' start"
  NVE_SPIN=$1 C3_R0=$2 C3_U0=$3 C3_PLANT=$4 C3_TARGET=$5 C3_MODE=run C3_NC=4000 C3_HL=0.002 C3_OUT=$D/$6.json \
    ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/$6.out 2>&1
  note "cert $1 plant '${4:-none}' rc $?"
}
# (-1) the test of the fix and its revert
NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 C3_MODE=selftest_npb ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/selftest_npb.out 2>&1; r1=$?
NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 C3_MODE=selftest_npb C3_REVERT=nPb_unscaled ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/selftest_npb_revert.out 2>&1; r2=$?
note "selftest_npb rc $r1 (must be 0); under revert rc $r2 (must be 1)"
if (( r1 != 0 || r2 != 1 )); then note "ALARM: the test of the fix does not behave; nothing else run"; note "LANE_DONE ALARM"; exit 3; fi
NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 C3_MODE=selftest_ivconv ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/selftest_ivconv.out 2>&1; r3=$?
NVE_SPIN=3/10 C3_R0=1.1492 C3_U0=0.7 C3_MODE=selftest_ivconv ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/selftest_ivconv_3_10.out 2>&1; r4=$?
NVE_SPIN=9/10 C3_R0=1.2639 C3_U0=-0.4 C3_MODE=selftest_ivconv C3_REVERT=iv_to_acb ${=PY313} -I -u scripts/_nve_c3_certify.py > $D/selftest_ivconv_revert.out 2>&1; r5=$?
note "selftest_ivconv rc 9/10 $r3, 3/10 $r4 (must be 0); under revert rc $r5 (must be 1)"
if (( r3 != 0 || r4 != 0 || r5 != 1 )); then note "ALARM: the test of A2 does not behave; nothing else run"; note "LANE_DONE ALARM"; exit 3; fi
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
