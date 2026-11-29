#!/bin/bash
# Must-fail control for KT4's pinned input (v1.3.0): a copy of the pinned pkl with ONE byte flipped must be refused
# before anything is loaded (exit 2, "KT4 REFUSED"). Prints MUSTFAIL OK / MUSTFAIL BROKEN.
cd "$(dirname "$0")/.." || exit 1
T="$(mktemp -d "${TMPDIR:-/tmp}/kt4pin.XXXXXX")" || exit 1
cp data/kt_double_z_r3_d6_n1.pkl "$T/flipped.pkl"
python3 -c "import sys; p=sys.argv[1]; b=bytearray(open(p,'rb').read()); b[len(b)//2]^=1; open(p,'wb').write(b)" "$T/flipped.pkl"
KT4_PIN_FILE="$T/flipped.pkl" .venv/bin/python scripts/_kt_clearcheck.py --quick > "$T/out.txt" 2>&1; rc=$?
cat "$T/out.txt" | head -3
if [ $rc -eq 2 ] && grep -q "KT4 REFUSED: pinned input" "$T/out.txt"; then echo "MUSTFAIL OK (rc $rc)"; exit 0; fi
echo "MUSTFAIL BROKEN (rc $rc)"; exit 1
