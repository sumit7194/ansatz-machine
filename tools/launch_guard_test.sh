#!/bin/zsh
# Must-fail tests of tools/guarded_launch.sh + launch_guard.py in a throwaway git repo (never a production tree).
# Each case states the exit code it MUST give; the command, when allowed, writes a marker file. Exit 0 iff all hold.
#   usage: launch_guard_test.sh SCRATCH_DIR
G=/Users/sumit/Github/conjecture_machine-b2fix/tools/guarded_launch.sh
T=$1/lgtest; rm -rf $T; mkdir -p $T/scripts; cd $T || exit 1
git init -q . && git config user.email t@t && git config user.name t
print -r -- 'touch ran.marker' > scripts/run.sh; print -r -- 'x = 1' > scripts/lib.py
git add . && git commit -qm init
H=$(git rev-parse --short=7 HEAD)
fails=0
INTERP=zsh
check() {   # name required_rc [setup...] then the launch
  local name=$1 req=$2; shift 2
  rm -f ran.marker
  zsh $G $T $LH $T/guard.log -- ${=INTERP} scripts/run.sh > /dev/null 2>&1; local rc=$?
  local ran=no; [[ -f ran.marker ]] && ran=yes
  local good=0; [[ $rc == $req ]] && { [[ $req == 0 && $ran == yes ]] || [[ $req != 0 && $ran == no ]]; } && good=1
  echo "$name: rc $rc (required $req), command ran: $ran -> $([[ $good == 1 ]] && echo ok || echo NOT AS REQUIRED)"
  [[ $good == 1 ]] || fails=1
}
LH=$H; check "A clean, right hash" 0
LH=0000000; check "B wrong hash" 7
LH=${H[1,5]}; check "C hash shorter than 7" 7
LH=$H; print -r -- 'touch ran.marker  # edited' > scripts/run.sh; check "D unstaged change to the launched script" 7
git add scripts/run.sh; check "E staged-only change" 7
git reset -q --hard
print -r -- 'y = 2' > scripts/lib.py; check "F unstaged change to another code file" 7
git checkout -q -- scripts/lib.py
print -r -- 'z = 3' > scripts/new.py; check "G untracked code file in scripts/" 7
rm scripts/new.py
git commit -q --allow-empty -m next; LH=$H; check "H HEAD moved past the launch hash" 7
LH=$(git rev-parse --short=7 HEAD); check "I clean again, new hash" 0
mkdir -p .venvx/bin; printf '#!/bin/zsh\nexec zsh "$@"\n' > .venvx/bin/py; chmod +x .venvx/bin/py
INTERP=.venvx/bin/py; check "J an untracked .venv* interpreter, code clean" 0
print -r -- 'z = 4' > scripts/new2.py; check "K a .venv* interpreter, but untracked code in scripts/" 7
rm scripts/new2.py; INTERP=zsh
echo "guard log lines: $(wc -l < guard.log)"
[[ $fails == 0 ]] && echo "LAUNCH GUARD TESTS: ALL AS REQUIRED" || echo "LAUNCH GUARD TESTS: NOT AS REQUIRED"
exit $fails
