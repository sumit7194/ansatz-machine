#!/bin/zsh
# Code tests of the k^3 certificate (CERT_PLAN.md + A1), BEFORE the registered run: the jets check (A1 item 6) and its
# planted wrong binomial; the full pipeline at the NON-target spin 3/5 (coarse: 1600 circle boxes, lasso pieces 0.006)
# with each plant (K1 even, K4 s1flip, K5 bigbeta and branchflip) and the revert tests (one check disabled at a time,
# with the plant it exists to catch). The target spins' readings are not computed here.
cd "${0:A:h}/.." || exit 1
PY=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
D=data/nve/fable_c3/tests
L=$D/tests.log
note() { echo "$(date '+%F %T') $*" >> $L }
jc() { note "jetcheck $1 plant '$2' start"; NVE_SPIN=$1 C3_R0=$3 C3_U0=0 C3_PLANT=$2 C3_MODE=jetcheck C3_OUT=$D/jetcheck_${1/\//_}${2:+_$2}.json ${=PY} -I -u scripts/_nve_c3_certify.py > $D/jetcheck_${1/\//_}${2:+_$2}.out 2>&1; note "jetcheck $1 '$2' rc $?" }
r35() { note "3/5 plant '$1' revert '$2' start"; NVE_SPIN=3/5 C3_R0=1.35 C3_U0=0 C3_PLANT=$1 C3_REVERT=$2 C3_MODE=run C3_TARGET=1/80 C3_NC=1600 C3_HL=0.006 C3_MATCH=$D/bound_3_5_float.json C3_OUT=$D/cert_3_5_${1:-none}_${2:-none}.json ${=PY} -I -u scripts/_nve_c3_certify.py > $D/cert_3_5_${1:-none}_${2:-none}.out 2>&1; note "3/5 '$1' '$2' rc $?" }
if [[ $1 != rest && $1 != rest2 ]]; then jc 9/10 "" 1.2639; jc 9/10 binom 1.2639; jc 3/10 "" 1.1492; jc 227/250 "" 1.3; fi
if [[ $1 == fix1 ]]; then r35 even ""; r35 homplant ""; r35 homplant homotopy; note "TESTS_DONE fix1"; exit 0; fi
[[ $1 == rest2 ]] || r35 "" ""
r35 even ""; r35 s1flip ""; r35 bigbeta ""; r35 branchflip ""
r35 s1flip k4; r35 bigbeta homotopy; r35 branchflip closure
note "TESTS_DONE"
