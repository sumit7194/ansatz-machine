#!/bin/zsh
# Addendum B2-6: deploy files to the Air copy from GIT OBJECTS at COMMIT, with content AND mode.
# Each file is written from its blob, its mode is SET from git (100755 -> 755, else 644), and both are verified at the
# Air end (sha256 and stat). A content hash alone does not see the mode (the B2-5 defect). Exit 0 only if all match.
#   usage: air_deploy.sh COMMIT path ...      (paths relative to the repo root)
set -e
cd /Users/sumit/Github/conjecture_machine-b2fix
C=$1; shift
[[ -n $C && $# -gt 0 ]] || { echo "usage: air_deploy.sh COMMIT path ..."; exit 1; }
EMPTY=e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
R='~/GitHub/ansatz-air-b2fix'
T=$(mktemp -d /private/tmp/claude-501/air_deploy.XXXXXX)
: > $T/expect.txt
for f in "$@"; do
  m=$(git ls-tree $C -- "$f" | awk '{print $1}')
  [[ -n $m ]] || { echo "not in git at $C: $f"; exit 1; }
  [[ $m == 100755 ]] && pm=755 || pm=644
  mkdir -p $T/tree/${f:h}
  git show "$C:$f" > $T/tree/$f
  chmod $pm $T/tree/$f
  h=$(shasum -a 256 < $T/tree/$f | awk '{print $1}')
  [[ -n $h && $h != $EMPTY ]] || { echo "EMPTY $f"; exit 1; }
  echo "$h $pm $f" >> $T/expect.txt
done
(cd $T/tree && tar cf - "$@") | ssh air "cd $R && tar xpf -"
for f in "$@"; do print -r -- "$f"; done | ssh air "cd $R && while read f; do echo \"\$(shasum -a 256 \"\$f\" | cut -c1-64) \$(stat -f %Lp \"\$f\") \$f\"; done" > $T/remote.txt
if diff $T/expect.txt $T/remote.txt; then
  echo "AIR DEPLOY MATCH: $# files, content and mode, source git $C"
  ssh air "cd $R && echo '$C (B2-6 deploy, content+mode, $# files, $(date '+%F %T'))' >> DEPLOY_COMMIT"
else
  echo "AIR DEPLOY MISMATCH (content or mode)"; exit 2
fi
