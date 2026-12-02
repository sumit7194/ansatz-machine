#!/bin/zsh
# Near-Kerr phase 1: the counting battery pass B0-B12 (scripts/nk_p1_batteries.py all), 1 core, sequential.
#   zsh tools/nk_p1_bat.sh <registered commit>        (the same hash given to guarded_launch). Log: logs/p1_batteries.log
# A9/A10: the registered commit is an ARGUMENT (no default from HEAD); the pass holds the worktree's lock
# (.nk_lane.lock, shared with the lane runner), makes scripts/ and tools/ read-only for the pass, runs the job in its
# own process group, and restores the code only once that group is empty (EXIT / INT / TERM / HUP). `all` itself
# refuses unless the code is pinned and read-only, at its start and its end.
cd "${0:A:h}/.." || exit 1
if [[ -z $1 ]]; then echo "REFUSE: no registered commit given (usage: tools/nk_p1_bat.sh <commit>)"; exit 3; fi
export NK_COMMIT=$1
LOCK=.nk_lane.lock
if ! mkdir $LOCK 2>/dev/null; then
  echo "REFUSE: $LOCK exists: a lane or a battery pass is using this worktree, or a crashed one left it (check first)"
  exit 3
fi
stale=$(find scripts tools ! -perm -u+w -print 2>/dev/null | head -3)
if [[ -n $stale ]]; then
  rmdir $LOCK
  echo "REFUSE: scripts/ or tools/ already read-only with no runner holding the lock (stale state?): $stale"; exit 3
fi
JOB=""
group_alive() { [[ -n $JOB ]] && pgrep -g $JOB >/dev/null 2>&1 }
stop_group() {
  if [[ -n $JOB ]]; then
    kill -TERM -$JOB 2>/dev/null
    while group_alive; do sleep 0.2; done
  fi
}
restore() { stop_group; chmod -R u+w scripts tools; rmdir $LOCK 2>/dev/null }
on_sig() { restore; exit $1 }
trap restore EXIT
trap 'on_sig 130' INT
trap 'on_sig 143' TERM
trap 'on_sig 129' HUP
chmod -R a-w scripts tools
export PY313=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
export PY314=/Users/sumit/Github/conjecture_machine/.venv/bin/python
L=data/nve/route1_check/nk/logs/p1_batteries.log
echo "batteries in $(pwd) at $(git rev-parse --short HEAD), pinned to $NK_COMMIT; code read-only" > $L
perl -e 'setpgrp(0, 0); exec @ARGV or die "exec: $!"' ${=PY313} -I -u scripts/nk_p1_batteries.py all >> $L 2>&1 & JOB=$!
wait $JOB
rc=$?
stop_group
echo "rc $rc; BAT_DONE" >> $L
exit $rc
