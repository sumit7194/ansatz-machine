#!/bin/zsh
# Air job runner for C2-AN item 1 at 4/5 (addendum C2-AN-3): a copy of ~/GitHub/ansatz-air/job.sh with its cd line
# changed to this run's own directory, plus one more PAUSE-ONLY condition: free memory under 20% (memory_pressure)
# pauses the job's own tree, recovery to 22% resumes it. Nothing is ever killed.
#   usage: c2an_job_air.sh NAME command...      (run from ~/GitHub/ansatz-air-c2an; detached with nohup)
cd ~/GitHub/ansatz-air-c2an || exit 1
name=$1; shift
log=logs/$name.log
glog=logs/guard_$name.log

tree() {
  local p=$1 c
  echo $p
  for c in $(pgrep -P $p); do tree $c; done
}

nice -n 15 "$@" >> $log 2>&1 &
pid=$!
echo $pid > logs/$name.pid
echo "$(date '+%F %T') started $name pid $pid: $*" >> $glog
stopped=0
while kill -0 $pid 2>/dev/null; do
  lvl=$(sysctl -n kern.memorystatus_vm_pressure_level)
  freegb=$(df -g ~ | awk 'NR==2{print $4}')
  freepct=$(memory_pressure | awk '/free percentage/{gsub("%","",$5); print $5+0}')
  [[ -z "$freepct" ]] && freepct=100
  if [[ lvl -ge 4 || freegb -lt 5 || freepct -lt 20 ]]; then
    if [[ stopped -eq 0 ]]; then
      pids=($(tree $pid))
      kill -STOP $pids; stopped=1
      echo "$(date '+%F %T') PAUSED pids $pids (pressure level $lvl, free $freegb GB, free mem $freepct%)" >> $glog
    fi
  elif [[ stopped -eq 1 && freepct -ge 22 ]]; then
    kill -CONT $pids; stopped=0
    echo "$(date '+%F %T') RESUMED pids $pids (pressure level $lvl, free $freegb GB, free mem $freepct%)" >> $glog
  fi
  sleep 30
done
wait $pid; rc=$?
echo "$(date '+%F %T') $name pid $pid exited rc $rc" >> $glog
echo "JOB_EXIT $rc" >> $log
