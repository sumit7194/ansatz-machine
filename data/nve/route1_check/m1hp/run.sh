#!/bin/zsh
# Addendum B2-4: run the new M1 (scripts/c2m_m1hp.py) for ONE saved segment, reading its cover (and old M1 record) only.
#   usage: run.sh mac|air LABEL grade|agree [SLICE i/n] ; extra env (M1HP_NT, M1HP_PLANT) passes through
# mac: inputs read in place from the b2fix production tree (never written); air: the hash-checked copies in air_inputs/.
cd /Users/sumit/Github/conjecture_machine-m1hp || exit 1
SITE=$1; LBL=$2; MODE=$3; SL=${4:-0/1}
if [[ $SITE == mac ]]; then
  IN=/Users/sumit/Github/conjecture_machine-b2fix/data/nve/route1_check; COV=$IN/c2/c2m_${LBL}_cover.json; OLD=$IN/c2/c2m_${LBL}_M1.jsonl; LOG=$IN/v7/c2m_${LBL}.log
else
  IN=data/nve/route1_check/m1hp/air_inputs; COV=$IN/c2m_${LBL}_cover.json; OLD=$IN/c2m_${LBL}_M1.jsonl; LOG=$IN/c2m_${LBL}.log
fi
[[ -f $COV && -f $LOG ]] || { echo "M1HP $LBL: missing input"; exit 2; }
grep -q "C2M_SEGMENT_DONE $LBL" $LOG || { echo "M1HP $LBL: the segment has not finished"; exit 2; }
read KC HALF <<< $(head -1 $LOG | awk '{print $6, $8}')
export C2M_LABEL=$LBL BOX=P2 NVE_SPIN=3/5 R1_R0=1.35 R1_KC=$KC R1_HALF=$HALF R1_FLOATS=route1_floats_v7B_3_5.json R1_RHOS=4 R1_MODE=F R1_TOLMODE=rel
export M1HP_COVER=$COV M1HP_OLDM1=$OLD M1HP_OUT=data/nve/route1_check/m1hp/$SITE SLICE=$SL
nice -n 10 /Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python -I -u scripts/c2m_m1hp.py $MODE
