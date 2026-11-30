#!/bin/zsh
# Addendum B2-5: the VERDICT STAGE ALONE from a SAVED cover (no CAPD recompute), under scripts/c2m_b25.py: the real
# verdict (R1_FULLCTL=1), the M2F/M2T0/M2T1 and M4 plants, the ELL plant (control ii), and engine gate B on the B2-5
# node file. Used for control (i) on E21 and the post-result regrade of E23.   usage: c2m_verdict_b25.sh LABEL KC HALF
cd /Users/sumit/Github/conjecture_machine-b2fix || exit 1
LBL=$1; KC=$2; HALF=$3
P13=/Users/sumit/Github/conjecture_machine-b2fix/.venv313/bin/python
P14=/Users/sumit/Github/conjecture_machine/.venv/bin/python
export C2M_LABEL=$LBL
export BOX=P2 NVE_SPIN=3/5 R1_R0=1.35 R1_KC=$KC R1_HALF=$HALF R1_FLOATS=route1_floats_v7B_3_5.json R1_RHOS=4 R1_MODE=F R1_TOLMODE=rel
read CODE BASE CCODE <<< $(${=P13} -I scripts/c2m_b25.py stamp 2>/dev/null | tail -1)
[[ -n $CODE && -n $CCODE ]] || { echo "=== $LBL: the B2-5 stamp could not be computed"; exit 1; }
COVJ=data/nve/route1_check/c2/c2m_${LBL}_cover.json
OK=$(${=P13} -I -c "import json; d = json.load(open('$COVJ')); print(1 if d['stop'] is None and d['n_leaves'] > 0 and d['code'] == '$CCODE' else 0)" 2>/dev/null)
echo "=== B2-5 verdict stage $LBL k_c $KC half $HALF verdict code $CODE cover code $CCODE base $BASE HEAD $(git rev-parse --short HEAD) $(date '+%F %T')"
[[ $OK == 1 ]] || { echo "=== $LBL: the saved cover is missing, not accepted, or from another code"; exit 3; }
echo "=== verdict (full controls) $(date '+%F %T')"; R1_FULLCTL=1 ${=P13} -I -u scripts/c2m_b25.py verdict; echo "verdict rc $?"
for pl in M2F M2T0 M2T1 M4 ELL; do
  echo "=== control $pl $(date '+%F %T')"; C2M_PLANT=$pl R1_FULLCTL=1 ${=P13} -I -u scripts/c2m_b25.py verdict; echo "control $pl rc $?"
done
echo "=== engine gate B $(date '+%F %T')"
NODES=data/nve/eps/route1_seg_nodes_$BASE.jsonl FLOATS=data/nve/eps/route1_floats_v7B_3_5.json \
  OUTJ=data/nve/eps/route1_seg_engineB_$BASE.jsonl R1_CODE=$CODE ${=P14} -I -u scripts/_nve_v7_engine_gate_B.py
echo "engine gate rc $?"
echo "=== B25_VERDICT_DONE $LBL $(date '+%F %T')"
