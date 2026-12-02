#!/bin/zsh
# Near-Kerr phase 1 launch gate (the Bridge, 2026-12-02). Launch only if the SUMMED CPU of niced processes (nice > 0,
# in cores, ps %cpu / 100) + this job's cores <= LIMIT. LIMIT is read from the config file at EVERY check (default
# data/nve/route1_check/nk/fleet_limit.conf, a single integer, untracked: 9 now, 8 during Sumit's office day, set when
# the Bridge relays it), so a change needs no commit and nothing restarts. A missing or non-integer file blocks (waits)
# rather than guessing. Logs the limit, its source, the niced sum and the top niced consumers at each decision.
#   usage: nk_niced_gate.sh CORES LOG -- command ...        (config path from NK_LIMIT_FILE)
CORES=$1; LOG=$2; shift 2; [[ $1 == -- ]] && shift
CONF=${NK_LIMIT_FILE:-/Users/sumit/Github/conjecture_machine-nk/data/nve/route1_check/nk/fleet_limit.conf}
while true; do
  LIMIT=$(tr -d ' \n' < $CONF 2>/dev/null)
  if [[ $LIMIT != <-> ]]; then
    echo "$(date '+%F %T') niced gate WAIT: no valid limit in $CONF ('$LIMIT')" >> $LOG; sleep 120; continue
  fi
  niced=$(ps -A -o nice=,%cpu= | awk '$1 > 0 {s += $2} END {printf "%.2f", s / 100}')
  top=$(ps -A -o nice=,%cpu=,comm= | awk '$1 > 0' | sort -k2 -rn | head -4 | awk '{printf "%s %s; ", $2, $3}')
  if python3 -c "import sys; sys.exit(0 if $niced + $CORES <= $LIMIT else 1)"; then
    echo "$(date '+%F %T') niced gate OK: niced fleet CPU $niced + $CORES <= $LIMIT (limit from $CONF); top niced: $top launching: $*" >> $LOG; break
  fi
  echo "$(date '+%F %T') niced gate WAIT: niced fleet CPU $niced + $CORES > $LIMIT (limit from $CONF); top niced: $top" >> $LOG
  sleep 120
done
exec "$@"
