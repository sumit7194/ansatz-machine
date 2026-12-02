#!/bin/zsh
# Near-Kerr phase 1 lane runner (A9; the Bridge): one nk_p1 lane, from this checkout pinned at its registered commit,
# with scripts/ and tools/ made READ-ONLY for the whole run, so the code cannot change while the lane runs.
#   NVE_SPIN=... R1_R0=... zsh nk_lane.sh <registered commit> <lane> <segments a:b,c:d,...> <eps> [NT] [NW]
# - Refuses (exit 3, nothing run) without all four arguments, without NVE_SPIN / R1_R0, or if any file or directory
#   in scripts/ or tools/ is ALREADY read-only: that is stale state from a crashed run, not a pass, and needs a look.
# - The restore (chmod u+w) is unconditional: a trap on EXIT, and on INT / TERM / HUP, which first send the job a
#   TERM (for all three: a background job of a non-interactive shell ignores INT) and wait for it, so the code is
#   never writable while a stage still runs. A pause (SIGSTOP) leaves the code read-only, as it should.
# - nk_p1 itself checks the pin (NK_COMMIT) at its start and end, and every stage checks the run's code hash.
cd "${0:A:h}/../../../.." || exit 1
if [[ -z $1 || -z $2 || -z $3 || -z $4 ]]; then
  echo "REFUSE: usage: nk_lane.sh <registered commit> <lane> <segments> <eps> [NT] [NW]"; exit 3
fi
if [[ -z $NVE_SPIN || -z $R1_R0 ]]; then echo "REFUSE: NVE_SPIN and R1_R0 must be set"; exit 3; fi
stale=$(find scripts tools ! -perm -u+w -print 2>/dev/null | head -3)
if [[ -n $stale ]]; then
  echo "REFUSE: scripts/ or tools/ already read-only (stale state from a crashed run?): $stale"; exit 3
fi
JOB=""
restore() { chmod -R u+w scripts tools }
on_sig() {
  # TERM to the job for every handled signal: an asynchronous job of a non-interactive shell ignores INT
  [[ -n $JOB ]] && { kill -TERM $JOB 2>/dev/null; wait $JOB 2>/dev/null }
  restore
  exit $2
}
trap restore EXIT
trap 'on_sig INT 130' INT
trap 'on_sig TERM 143' TERM
trap 'on_sig HUP 129' HUP
chmod -R a-w scripts tools
export NK_COMMIT=$1 NK_LANE=$2 NK_SEGS=$3 NK_EPS=$4 NK_NT=${5:-140} NK_NW=${6:-250}
export PY313=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
export PY314=/Users/sumit/Github/conjecture_machine/.venv/bin/python
echo "lane $NK_LANE in $(pwd) at $(git rev-parse --short HEAD), pinned to $NK_COMMIT; code read-only; $(date '+%F %T')"
${=PY313} -I -u scripts/nk_p1.py & JOB=$!
wait $JOB
rc=$?
JOB=""
echo "lane $NK_LANE rc $rc; $(date '+%F %T')"
exit $rc
