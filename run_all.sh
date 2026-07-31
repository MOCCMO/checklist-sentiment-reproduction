#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"
source .venv/bin/activate
python scripts/check_environment.py
python scripts/prepare_upstream.py
python scripts/record_versions.py
python scripts/prepare_sst2.py
python scripts/prepare_model.py
python scripts/run_sst2_baseline.py
python scripts/run_checklist_suite.py
python scripts/analyze_failures.py
python scripts/validate_results.py
python scripts/generate_report.py
