#!/bin/bash
set -eu
source env.sh
python restore_predictions.py
python verify.py
python rank.py
python evaluate.py
python extra.py
python compare2.py
python combined.py
python thresholds.py
python seedsummary.py
python extension/additional.py
python extension/compare_rules.py
python predpack.py
