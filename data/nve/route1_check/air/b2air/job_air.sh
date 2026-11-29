#!/bin/zsh
# (B) base2 fix, Air lane: the pause-only guard of air/v7_job.sh, adapted to the Air (8 GB, shared with Planetes's O-2,
# which has priority). PAUSE (SIGSTOP the whole tree) when free memory < 25% or free disk < 5 GB, RESUME at >= 27%:
# above Planetes's ~20% guard, so we pause first. Nothing is ever killed. nice 10.
#   usage: job_air.sh NAME command...
cd $HOME/GitHub/ansatz-air-b2fix || exit 1
L=data/nve/route1_check/v7; mkdir -p $L
name=$1; shift
log=$L/$name.log
glog=$L/guard_$name.log
tree() {
  local p=$1 c
  echo $p
  for c in $(pgrep -P $p); do tree $c; done
}
nice -n 10 "$@" >> $log 2>&1 &
pid=$!
echo $pid > $L/$name.pid
echo "$(date '+%F %T') started $name pid $pid: $*" >> $glog
stopped=0
while kill -0 $pid 2>/dev/null; do
  free=$(memory_pressure | awk '/free percentage/{gsub("%","",$NF); print $NF}')
  freegb=$(df -g ~ | awk 'NR==2{print $4}')
  if [[ free -lt 25 || freegb -lt 5 ]]; then
    if [[ stopped -eq 0 ]]; then
      pids=($(tree $pid))
      kill -STOP $pids; stopped=1
      echo "$(date '+%F %T') PAUSED pids $pids (free memory $free%, free disk $freegb GB)" >> $glog
    fi
  elif [[ stopped -eq 1 && free -ge 27 ]]; then
    kill -CONT $pids; stopped=0
    echo "$(date '+%F %T') RESUMED pids $pids (free memory $free%, free disk $freegb GB)" >> $glog
  fi
  sleep 30
done
wait $pid; rc=$?
echo "$(date '+%F %T') $name pid $pid exited rc $rc" >> $glog
echo "JOB_EXIT $rc" >> $log
