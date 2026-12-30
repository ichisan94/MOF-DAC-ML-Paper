set -eu
source env.sh
mkdir -p supplement
g++ -std=c++17 -O3 restricted.cpp -o restricted
python restricted.py
python paired.py
python otherseeds.py
python seedsummary.py
python control.py
python thresholds.py
python charts3.py
