#!/bin/zsh
# Grading of Fable's c3 answer (plan data/nve/fable_c3/GRADING.md): runs the named steps in order, 1 core, each a
# separate python -I process. Launched through tools/nk_niced_gate.sh and guarded_launch.sh, in its own process group.
#   zsh tools/fable_c3_lane.sh STEP ...      steps: fable_copy formula engine_9_10 bound_9_10 engine_3_10 bound_3_10
#                                                   engine_rest
cd "${0:A:h}/.." || exit 1
PY=/Users/sumit/Github/conjecture_machine/.venv/bin/python
D=data/nve/fable_c3
LOG=$D/lane.log
FABLE_SRC=/Users/sumit/Github/fable_briefs/answers/2026-12-02_ansatz_FABLE_part3_code.py
FABLE_SHA=cf9e86625f63829e7d98a80351292573bf4783e8448788a1811fbcc5220d5818
note() { echo "$(date '+%F %T') $*" >> $LOG }
eng() {   # spin R0 radii
  note "engine $1 start"
  NVE_SPIN=$1 C3_R0=$2 C3_RADII=$3 C3_NP=16 ${=PY} -I -u scripts/fable_c3_engine.py > $D/engine_${1/\//_}.out 2>&1
  note "engine $1 rc $?"
}
for step in "$@"; do
  case $step in
    fable_copy)
      # untrusted code: a fresh empty directory, hash checked against the Bridge's copy, run with -I from elsewhere
      FD=$(mktemp -d "${TMPDIR:-/tmp}/fable_c3_copy.XXXXXX")
      cp $FABLE_SRC $FD/fable_code.py
      sha=$(shasum -a 256 $FD/fable_code.py | cut -d' ' -f1)
      if [[ $sha != $FABLE_SHA ]]; then note "fable_copy REFUSED: sha $sha"; continue; fi
      note "fable_copy start (sha256 $sha, dir $FD)"
      ( cd $D && ${=PY} -I -B $FD/fable_code.py > fable_code_run.out 2>&1 ); note "fable_copy rc $?"
      rm -rf $FD ;;
    formula)
      for sr in 3/10:1.14923 3/5:1.35 4/5:1.33817 9/10:1.26391 227/250:1.3; do
        note "formula ${sr%%:*} start"
        NVE_SPIN=${sr%%:*} C3_R0=${sr##*:} ${=PY} -I -u scripts/fable_c3_formula.py >> $D/formula.out 2>&1
        note "formula ${sr%%:*} rc $?"
      done ;;
    engine_9_10) eng 9/10 1.26391 1/50,1/200,1/80,0.0236 ;;
    engine_3_10) eng 3/10 1.14923 1/50,1/320,1/100,1/20,1/10,1/5,0.28 ;;
    engine_rest) eng 3/5 1.35 1/50; eng 4/5 1.33817 1/50; eng 227/250 1.3 1/50 ;;
    bound_9_10|bound_3_10)
      s=${step#bound_}; s=${s/_/\/}
      if [[ $s == 9/10 ]]; then r0=1.2639; u0=-0.4; else r0=1.1492; u0=0.7; fi
      note "bound $s start"
      NVE_SPIN=$s C3_R0=$r0 C3_U0=$u0 C3_NK=256 ${=PY} -I -u scripts/fable_c3_bound.py > $D/bound_${s/\//_}.out 2>&1
      note "bound $s rc $?" ;;
    *) note "unknown step $step" ;;
  esac
done
note "LANE_DONE $*"
