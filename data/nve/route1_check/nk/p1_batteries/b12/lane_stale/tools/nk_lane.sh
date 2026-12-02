#!/bin/zsh
# Near-Kerr phase 1 lane runner (A9, A10; the Bridge): one nk_p1 lane, from this checkout pinned at its registered
# commit, with scripts/ and tools/ READ-ONLY for the whole run, so the code cannot change while any stage runs.
#   NVE_SPIN=... R1_R0=... zsh tools/nk_lane.sh <registered commit> <lane> <segments a:b,c:d,...> <eps> [NT] [NW]
# - Refuses (exit 3, nothing run) without its four arguments or NVE_SPIN / R1_R0; if another runner holds the
#   worktree's lock (.nk_lane.lock, taken by an atomic mkdir); or if anything in scripts/ or tools/ is already
#   read-only. A held lock or read-only code with no runner alive is stale state from a crashed run: check that no
#   lane is running in this worktree before clearing it. It is not a pass.
# - A10: the job runs in its OWN PROCESS GROUP (perl setpgrp, then exec), and so does every stage it starts (prove,
#   verdict, gate, floats). The restore is unconditional, on EXIT and on INT / TERM / HUP, and it first sends TERM to
#   the WHOLE group and waits until the group is EMPTY. So no stage ever runs with writable code, after a signal or
#   after a normal end with a straggler. A pause (SIGSTOP) leaves the code read-only, as it should.
# - nk_p1 itself refuses to run unless the code is read-only and pinned (NK_COMMIT) at its start and its end, and
#   every stage checks the run's code hash.
cd "${0:A:h}/.." || exit 1
if [[ -z $1 || -z $2 || -z $3 || -z $4 ]]; then
  echo "REFUSE: usage: tools/nk_lane.sh <registered commit> <lane> <segments> <eps> [NT] [NW]"; exit 3
fi
if [[ -z $NVE_SPIN || -z $R1_R0 ]]; then echo "REFUSE: NVE_SPIN and R1_R0 must be set"; exit 3; fi
LOCK=.nk_lane.lock
if ! mkdir $LOCK 2>/dev/null; then
  echo "REFUSE: $LOCK exists: another runner is using this worktree, or a crashed one left it (check for a running lane first)"
  exit 3
fi
stale=$(find scripts tools ! -perm -u+w -print 2>/dev/null | head -3)
if [[ -n $stale ]]; then
  rmdir $LOCK
  echo "REFUSE: scripts/ or tools/ already read-only with no runner holding the lock (stale state from a crashed run?): $stale"
  exit 3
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
export NK_COMMIT=$1 NK_LANE=$2 NK_SEGS=$3 NK_EPS=$4 NK_NT=${5:-140} NK_NW=${6:-250}
export PY313=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
export PY314=/Users/sumit/Github/conjecture_machine/.venv/bin/python
echo "lane $NK_LANE in $(pwd) at $(git rev-parse --short HEAD), pinned to $NK_COMMIT; code read-only; $(date '+%F %T')"
perl -e 'setpgrp(0, 0); exec @ARGV or die "exec: $!"' zsh -c 'echo $$ > probe.pid; sleep 600 & echo $! > child.pid; if touch scripts/probe_w 2>/dev/null || echo x >> scripts/a.py 2>/dev/null; then echo WRITABLE; else echo READONLY; fi; [[ -n $NK_SLEEP ]] && sleep $NK_SLEEP; exit 0' & JOB=$!
wait $JOB
rc=$?
stop_group
echo "lane $NK_LANE rc $rc; $(date '+%F %T')"
exit $rc
