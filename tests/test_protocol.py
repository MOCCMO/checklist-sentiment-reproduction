import json
from pathlib import Path
ROOT=Path(__file__).parents[1]
def test_strict_runner(): assert 'set -euo pipefail' in (ROOT/'run_all.sh').read_text()
def test_no_declarative_check_true(): assert 'check(True)' not in ''.join(p.read_text(errors='ignore') for p in (ROOT/'scripts').glob('*.py'))
def test_label_contract_source(): assert '"NEGATIVE":0,"POSITIVE":1' in (ROOT/'scripts/prepare_model.py').read_text()
