#!/bin/zsh
# Launch only through the guard (tools/launch_guard.py): refuse unless HEAD of REPO is HASH and the code the command runs
# is committed. On OK, exec the command (so the launched PID is the command's own); on refusal, exit 7 and run nothing.
#   usage: guarded_launch.sh REPO HASH LOG -- command ...
REPO=$1; HASH=$2; LOG=$3; shift 3
[[ $1 == -- ]] && shift
/usr/bin/python3 -I /Users/sumit/Github/conjecture_machine-b2fix/tools/launch_guard.py --repo "$REPO" --head "$HASH" --log "$LOG" -- "$@" || exit 7
cd "$REPO" || exit 7
exec "$@"
