# Validation report

Overall: **FAIL**

- PASS: 6
- FAIL: 1
- MANUAL_REVIEW_REQUIRED: 2
- SKIPPED: 5

- **PASS** — cloud_resources_recorded: environment/cloud_resources.txt
- **PASS** — upstream_commit_recorded: 4e6e5e33a26f30c20ed602b2050f6c73e123cc23
- **FAIL** — official_suite_load: logs/suite_compatibility_load_error.log
- **SKIPPED** — model_revision_pinned: environment/model_manifest.json
- **SKIPPED** — sst2_hash_fixed: data/manifests/sst2_manifest.json
- **SKIPPED** — sst2_predictions: results/sst2_predictions.csv
- **SKIPPED** — checklist_results: results/checklist_case_results.csv
- **SKIPPED** — label_mapping: model download step not reached
- **PASS** — requirements_exact: requirements-lock.txt
- **PASS** — cache_not_in_git: gitignore and git ls-files audit
- **PASS** — venv_not_in_git: gitignore and git ls-files audit
- **MANUAL_REVIEW_REQUIRED** — file_size_limit: requires final git object audit
- **PASS** — run_all_strict_mode: run_all.sh
- **MANUAL_REVIEW_REQUIRED** — scientific_claim_review: human review required
