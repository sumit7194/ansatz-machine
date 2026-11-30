#!/bin/zsh
# Addendum B2-6 tests of scripts/c2m_log_check2.py: must-fail logs give 4, must-pass logs give 0. Exit 0 iff all hold.
cd /Users/sumit/Github/conjecture_machine-b2fix || exit 1
B=data/nve/route1_check/b26; V=data/nve/route1_check/v7; fails=0
t() { python3 -I scripts/c2m_log_check2.py $2 > /dev/null; local rc=$?; local ok=$([[ $rc == $1 ]] && echo ok || echo "NOT AS REQUIRED")
      echo "$3: rc $rc (required $1) -> $ok"; [[ $rc == $1 ]] || fails=1; }
t 4 $B/c2m_E20_permdenied_20261130_0704.log "must-fail: Air E20, permission denied, never ran"
t 4 $B/c2m_E21_truncated_before_DONE.log "must-fail: Mac E21 truncated before its DONE line"
t 4 $V/c2m_E23.log "must-fail: Mac E23 original (M2 Tracebacks after the ALARM; the old check's case)"
t 0 $V/c2m_E19.log "must-pass: Mac E19"
t 0 $V/c2m_E21.log "must-pass: Mac E21"
t 0 $B/air_c2m_E18.log "must-pass: Air E18"
echo "old check on the E20 log, for the record: $(python3 -I scripts/c2m_log_check.py $B/c2m_E20_permdenied_20261130_0704.log; echo rc $?)"
[[ $fails == 0 ]] && echo "B2-6 LOG CHECK TESTS: ALL AS REQUIRED" || echo "B2-6 LOG CHECK TESTS: NOT AS REQUIRED"
exit $fails
