#!/bin/bash
set -euo pipefail
source env.sh
mkdir -p scan results figures predictions
if test -e compact.npy || test -e scan/U_00_5.npy;then
 echo 'Please extract to a new directory for a clean run. Cached arrays could mix different inputs.'
 exit 1
fi
if test -f sorbaMOF_descriptor_data_v1.0.csv; then python prep.py; else test -f X.npy && test -f targets.csv && test -f cols || exit 2; fi
python benchmark.py 6 501234 6
python scale.py
python full.py
python rank.py
python evidence.py
python controls.py
python matched.py
python check_screen.py
python evaluate.py
python extra.py
python verify.py
python plots.py screen models atlas
python supplementplots.py
python art.py
