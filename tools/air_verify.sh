#!/bin/zsh
# Addendum B2-6: before any Air launch, verify that every listed Air file has the content (sha256) AND mode of its git
# blob at COMMIT. The Air copy is not a git checkout, so this stands in for the launch guard there. Exit 0 iff all match;
# exit 7 (refuse the launch) on any mismatch or missing file. Prints the mismatches.
#   usage: air_verify.sh COMMIT path ...      or   air_verify.sh COMMIT --list FILE
cd /Users/sumit/Github/conjecture_machine-b2fix || exit 7
C=$1; shift
if [[ $1 == --list ]]; then files=("${(@f)$(< $2)}"); else files=("$@"); fi
[[ -n $C && ${#files} -gt 0 ]] || { echo "usage: air_verify.sh COMMIT path ..."; exit 7; }
R='~/GitHub/ansatz-air-b2fix'
T=$(mktemp -d /private/tmp/claude-501/air_verify.XXXXXX)
: > $T/expect.txt
for f in $files; do
  m=$(git ls-tree $C -- "$f" | awk '{print $1}')
  [[ -n $m ]] || { echo "not in git at $C: $f"; exit 7; }
  [[ $m == 100755 ]] && pm=755 || pm=644
  echo "$(git show "$C:$f" | shasum -a 256 | awk '{print $1}') $pm $f" >> $T/expect.txt
done
for f in $files; do print -r -- "$f"; done | ssh air "cd $R && while read f; do if [ -f \"\$f\" ]; then echo \"\$(shasum -a 256 \"\$f\" | cut -c1-64) \$(stat -f %Lp \"\$f\") \$f\"; else echo \"MISSING - \$f\"; fi; done" > $T/remote.txt
if diff $T/expect.txt $T/remote.txt > $T/diff.txt; then
  echo "$(date '+%F %T') AIR VERIFY OK: ${#files} files match git $C in content and mode"; exit 0
else
  echo "$(date '+%F %T') AIR VERIFY REFUSED: mismatches against git $C:"; cat $T/diff.txt; exit 7
fi
