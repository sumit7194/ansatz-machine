#!/bin/zsh
# Near-Kerr phase 1: batteries B0-B11 (scripts/nk_p1_batteries.py all), 1 core, sequential. Log: logs/p1_batteries.log.
# Runs in the checkout that holds this file (A4: worktree-independent; ${0:A:h} is this file's directory).
cd "${0:A:h}/../../../.." || exit 1
export PY313=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
export PY314=/Users/sumit/Github/conjecture_machine/.venv/bin/python
export NK_COMMIT=${NK_COMMIT:-$(git rev-parse HEAD)}       # A8: the commit this pass is pinned to (guarded_launch checked it)
echo "batteries in $(pwd) at $(git rev-parse --short HEAD), pinned to $NK_COMMIT" > data/nve/route1_check/nk/logs/p1_batteries.log
${=PY313} -I -u scripts/nk_p1_batteries.py all >> data/nve/route1_check/nk/logs/p1_batteries.log 2>&1
echo "rc $?; BAT_DONE" >> data/nve/route1_check/nk/logs/p1_batteries.log
