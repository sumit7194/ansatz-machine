#!/bin/zsh
# Near-Kerr phase 0, amendment A1: the S1 engine-floor check (scripts/nk_engine_floor.py), 1 core. Log: logs/a1.log.
cd /Users/sumit/Github/conjecture_machine-nk || exit 1
P14=/Users/sumit/Github/conjecture_machine/.venv/bin/python
E=data/nve/eps
env NVE_SPIN=3/10 R1_R0=1.1492 R1_KC=3/1280 R1_HALF=1/1280 R1_CODE=a1 \
    NODES=$E/route1_seg_nodes_nk_3_10_kc3o1280h1o1280_Fk2_NT140_NW190_d1818de00eb5fb14.jsonl \
    NODES70=$E/route1_seg_nodes_nk_3_10_kc3o1280h1o1280_Fk2_NT70_NW190_6caff5c3eceec328.jsonl \
    FLOATS=$E/route1_floats_prod_3_10.json OUTJ=data/nve/route1_check/nk/engine_floor_S1.jsonl \
    ${=P14} -I -u scripts/nk_engine_floor.py > data/nve/route1_check/nk/logs/a1.log 2>&1
echo "rc $?; A1_DONE" >> data/nve/route1_check/nk/logs/a1.log
