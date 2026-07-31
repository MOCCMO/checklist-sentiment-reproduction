#!/usr/bin/env python3
"""Standard-library-only verification for a successful neutral export."""
import hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; base=ROOT/'data/official_suite'
cases=base/'checklist_sentiment_cases.jsonl'; tests=base/'checklist_sentiment_tests.json'
if not cases.exists(): raise SystemExit('portable export unavailable')
rows=[json.loads(line) for line in cases.open(encoding='utf-8')]
inventory=json.loads(tests.read_text())
types={row['test_type'] for row in rows}
assert {'MFT','INV','DIR'} <= types
assert all(row['test_name'] and row['case_id'] for row in rows)
assert all(row['original_text'] not in (None,'') for row in rows)
assert len({row['test_name'] for row in rows}) == len(inventory)
print(json.dumps({'cases':len(rows),'tests':len(inventory),'sha256':hashlib.sha256(cases.read_bytes()).hexdigest()}))
