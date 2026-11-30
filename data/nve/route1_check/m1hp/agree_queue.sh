#!/bin/zsh
# B2-4 control (a): run the agreement mode over a list of SITE:LABEL, in order; halt this queue (and flag the other)
# on the first STOP or error. usage: agree_queue.sh QNAME SITE:LABEL ...
cd /Users/sumit/Github/conjecture_machine-m1hp/data/nve/route1_check/m1hp || exit 1
Q=$1; shift
for it in "$@"; do
  [[ -f logs/AGREE_STOP ]] && { echo "$(date '+%F %T') $Q: AGREE_STOP present, halting"; exit 3; }
  SITE=${it%%:*}; LBL=${it##*:}
  echo "$(date '+%F %T') $Q: start $SITE $LBL"
  zsh run.sh $SITE $LBL agree > logs/agree_${SITE}_${LBL}.log 2>&1
  rc=$?
  verdict=$(python3 -c "import json; print(json.load(open('$SITE/m1hp_${LBL}_agree.json'))['verdict'])" 2>/dev/null)
  echo "$(date '+%F %T') $Q: $SITE $LBL rc $rc verdict ${verdict:-NONE}"
  if [[ "$rc" != "0" || "${verdict}" != "AGREE" ]]; then
    echo "$Q $SITE $LBL rc $rc verdict ${verdict:-NONE}" >> logs/AGREE_STOP
    exit 3
  fi
done
echo "$(date '+%F %T') $Q: QUEUE_DONE"
