#!/bin/bash
set -eu
source env.sh
mkdir -p audit
bash reproduce.sh
python shuf.py
g++ -std=c++17 -O3 shuffle.cpp -o shuffle
./shuffle < null.in >audit/shuffle.csv
python groups.py
python net.py
python tests.py
python simultaneous.py
python newfit.py
python sensitivity.py
python repeat.py
python boot.py
python compare2.py
python combined.py
python charts2.py
python atlas2.py
python extension/additional.py
python extension/compare_rules.py
python extension/charts.py
