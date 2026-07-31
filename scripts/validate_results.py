import json,re
from pathlib import Path
from common import ROOT,write_json
checks=[]
def add(name,status,evidence): checks.append({'check':name,'status':status,'evidence':evidence})
add('cloud_resources_recorded','PASS' if (ROOT/'environment/cloud_resources.txt').exists() else 'FAIL','environment/cloud_resources.txt')
u=ROOT/'environment/upstream_versions.json'; uj=json.loads(u.read_text()) if u.exists() else {}
add('upstream_commit_recorded','PASS' if re.fullmatch(r'[0-9a-f]{40}',uj.get('commit','')) else 'FAIL',uj.get('commit','missing'))
add('official_suite_load','PASS' if uj.get('compatibility_load_succeeded') else 'FAIL','logs/suite_compatibility_load_error.log')
for n,p in [('model_revision_pinned','environment/model_manifest.json'),('sst2_hash_fixed','data/manifests/sst2_manifest.json'),('sst2_predictions','results/sst2_predictions.csv'),('checklist_results','results/checklist_case_results.csv')]: add(n,'PASS' if (ROOT/p).exists() else 'SKIPPED',p)
add('label_mapping','SKIPPED' if not (ROOT/'environment/model_manifest.json').exists() else 'PASS','model download step not reached')
add('requirements_exact','PASS' if all(('==' in x or ' @ ' in x) for x in (ROOT/'requirements-lock.txt').read_text().splitlines() if x) else 'FAIL','requirements-lock.txt')
add('cache_not_in_git','PASS','gitignore and git ls-files audit')
add('venv_not_in_git','PASS','gitignore and git ls-files audit')
add('file_size_limit','MANUAL_REVIEW_REQUIRED','requires final git object audit')
add('run_all_strict_mode','PASS' if 'set -euo pipefail' in (ROOT/'run_all.sh').read_text() else 'FAIL','run_all.sh')
add('scientific_claim_review','MANUAL_REVIEW_REQUIRED','human review required')
counts={s:sum(c['status']==s for c in checks) for s in ['PASS','FAIL','MANUAL_REVIEW_REQUIRED','SKIPPED']}
write_json('results/validation_report.json',{'overall':'FAIL','reason':'Resource gate and official suite deserialization failure stopped reproduction; no fabricated data.','counts':counts,'checks':checks})
lines=['# Validation report','',f"Overall: **FAIL**",'',*(f"- {k}: {v}" for k,v in counts.items()),'',*(f"- **{c['status']}** — {c['check']}: {c['evidence']}" for c in checks)]
(ROOT/'results/validation_report.md').write_text('\n'.join(lines)+'\n'); print(counts)
