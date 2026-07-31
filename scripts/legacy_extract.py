#!/usr/bin/env python3
"""Auditable, bounded legacy-suite loader (no model or ML stack dependencies).

The three combinations derive from the 2020 upstream lower bounds and the
pre-Python-3.8 code-object signature exposed by the pickle.  This script does
not install torch, transformers, datasets, spaCy, or matplotlib.  spaCy is not
imported by the object graph needed to deserialize the published suite.
"""
import csv
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUITE = ROOT / "upstream/checklist/release_suites/sentiment_suite.pkl"
MATRIX = ROOT / "environment/legacy_compatibility_matrix.csv"
LOG = ROOT / "logs/legacy_unpickle.log"
COMBINATIONS = [
    ("3.9", "0.0.11-source", "0.3.1.1", "not-installed", "1.19.5"),
    ("3.8", "0.0.11-source", "0.3.3", "not-installed", "1.19.5"),
    ("3.10", "0.0.11-source", "0.3.9", "not-installed", "1.23.5"),
]

LOADER = r'''import json,sys,types,traceback
sys.path.insert(0, sys.argv[1])
for mod,name in [('checklist.viewer.test_summarizer','TestSummarizer'),('checklist.viewer.suite_summarizer','SuiteSummarizer')]:
    stub=types.ModuleType(mod); setattr(stub,name,type(name,(),{})); sys.modules[mod]=stub
from checklist.test_suite import TestSuite
suite=TestSuite.from_file(sys.argv[2])
print(json.dumps({'tests':len(suite.tests),'case_groups':sum(len(t.data) for t in suite.tests.values())}))
'''

def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def main():
    rows=[]; transcripts=[]
    for py, checklist, dill, spacy, numpy in COMBINATIONS:
        # A single directory is deliberately replaced, so no multiple runtimes accumulate.
        subprocess.run(["rm", "-rf", str(ROOT / ".venv-legacy")], check=True)
        create=subprocess.run(["uv","venv","--python",py,str(ROOT/".venv-legacy")],capture_output=True,text=True)
        if create.returncode:
            rows.append([py,checklist,dill,spacy,False,"InterpreterUnavailable",create.stderr.strip(),0])
            transcripts.append(create.stdout+create.stderr); continue
        exe=ROOT/".venv-legacy/bin/python"
        install=subprocess.run(["uv","pip","install","--python",str(exe),f"dill=={dill}",f"numpy=={numpy}","munch==2.5.0","pycountry==20.7.3","setuptools==59.6.0"],capture_output=True,text=True)
        run=subprocess.run([str(exe),"-c",LOADER,str(ROOT/"upstream/checklist"),str(SUITE)],capture_output=True,text=True) if install.returncode == 0 else install
        size=sum(p.stat().st_size for p in (ROOT/".venv-legacy").rglob('*') if p.is_file())
        last=(run.stderr.strip().splitlines() or [""])[-1]
        error_type=last.split(':',1)[0] if run.returncode else ""
        rows.append([py,checklist,dill,spacy,run.returncode==0,error_type,last,size])
        transcripts.append(f"=== Python {py}; dill {dill}; numpy {numpy} ===\n{create.stdout}{create.stderr}{install.stdout}{install.stderr}{run.stdout}{run.stderr}")
    MATRIX.parent.mkdir(exist_ok=True); LOG.parent.mkdir(exist_ok=True)
    with MATRIX.open('w',newline='') as out:
        writer=csv.writer(out); writer.writerow(['python_version','checklist_version','dill_version','spacy_version','load_success','error_type','error_message','environment_size']); writer.writerows(rows)
    LOG.write_text('\n'.join(transcripts))
    print(json.dumps({'pickle_sha256':sha256(SUITE),'attempts':len(rows),'success':any(r[4] for r in rows)}))
    return 0 if any(r[4] for r in rows) else 2

if __name__ == '__main__': raise SystemExit(main())
