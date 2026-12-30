#!/bin/bash
set -eu
source env.sh
mkdir -p scan
python fit_save.py bench "${1:-2}"
python cv_save.py "${1:-2}"
python fit_save.py large "${1:-2}"
python wide_save.py
python seeds_save.py
python diagnostic_save.py "${1:-2}"
python - <<'PY'
import json,pathlib
checks=[json.loads(p.read_text()) for p in pathlib.Path('fitted').glob('*/*/*.json')]
assert len(checks)==1076 and all(row['match'] for row in checks), 'Check refit records and log'
print('All saved fit checks passed.')
PY
