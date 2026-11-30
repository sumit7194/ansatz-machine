#!/bin/zsh
# (B) base2 fix, Air lane: every segment of manifest lane $1 (C2_B2FIX_MANIFEST.txt), in order, one at a time, as
# air/c2m_prod.sh, with ONE addition: before each segment, if the file STOP_LANE exists the lane stops there (the
# B5-fails rule: stop at the next segment boundary). The split: the Air runs lane A (D8, D10, ..., D26) and the Mac
# runs lane B (D9, ..., D27) after B5, so no segment runs twice.
#   usage: c2m_lane_air.sh A
cd $HOME/GitHub/ansatz-air-b2fix || exit 1
LANE=$1
echo "$(date '+%F %T') lane $LANE (Air): split = Air lane A (D8 D10 ... D26), Mac lane B (D9 D11 ... D27) after B5"
while read ln lbl kc half; do
  [[ $ln == $LANE ]] || continue
  if [[ -e STOP_LANE ]]; then echo "$(date '+%F %T') lane $LANE: STOP_LANE present, stopping before $lbl"; break; fi
  echo "$(date '+%F %T') lane $LANE: start $lbl ($kc, half $half)"
  data/nve/route1_check/air/b2air/c2m_segment_air.sh $lbl $kc $half < /dev/null >> data/nve/route1_check/v7/c2m_$lbl.log 2>&1
  echo "$(date '+%F %T') lane $LANE: $lbl exited rc $?"
done < data/nve/route1_check/C2_B2FIX_MANIFEST.txt
echo "$(date '+%F %T') lane $LANE: C2M_PROD_LANE_DONE"
