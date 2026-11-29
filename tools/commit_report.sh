#!/bin/zsh
# Print the last commit and what the remote holds, straight from git, for pasting into reports (never type a hash).
#   usage: tools/commit_report.sh [repo-or-worktree-dir]     (default: current directory)
d=${1:-.}
git -C "$d" fetch -q 2>/dev/null
h=$(git -C "$d" rev-parse --short HEAD)
b=$(git -C "$d" rev-parse --abbrev-ref HEAD)
u=$(git -C "$d" rev-parse --short "@{u}" 2>/dev/null || echo none)
echo "commit $h on $b; pushed $u$([ "$h" = "$u" ] && echo ' (up to date)' || echo ' (NOT the same: unpushed or behind)')"
