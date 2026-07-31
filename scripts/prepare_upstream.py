import hashlib,json,subprocess,tarfile,traceback
from common import ROOT,sha256,write_json,load_suite
repo=ROOT/"upstream/checklist"; arc=repo/"release_suites/sentiment_suite.tar.gz"; out=repo/"release_suites/extracted"
out.mkdir(exist_ok=True); tarfile.open(arc).extractall(out,filter="data")
p=out/"sentiment_suite.pkl"; first_error=None
try:
    import dill; dill.load(open(p,"rb"))
except Exception: first_error=traceback.format_exc(); (ROOT/"logs/suite_original_load_error.log").write_text(first_error)
tests=[]; compatibility_error=None
try:
    s=load_suite()
    for name,t in s.tests.items(): tests.append({"name":name,"capability":t.meta.get("capability",""),"type":t.meta.get("type",t.__class__.__name__.replace("Test","").upper()),"cases":len(t.data)})
except Exception:
    compatibility_error=traceback.format_exc(); (ROOT/"logs/suite_compatibility_load_error.log").write_text(compatibility_error)
write_json("environment/upstream_versions.json",{"commit":subprocess.check_output(["git","-C",repo,"rev-parse","HEAD"],text=True).strip(),"license":"MIT","checklist_version":"0.0.11","official_sentiment_archive":"release_suites/sentiment_suite.tar.gz","archive_sha256":sha256(arc),"suite_file":"release_suites/extracted/sentiment_suite.pkl","suite_sha256":sha256(p),"official_test_count":len(tests) if not compatibility_error else None,"official_case_groups":sum(x["cases"] for x in tests) if tests else None,"original_load_succeeded":first_error is None,"compatibility_load_succeeded":compatibility_error is None,"compatibility":"Viewer imports were stubbed without modifying upstream, but the legacy serialized Python code object is incompatible with Python 3.11/3.12.","tests":tests})
if compatibility_error: raise SystemExit("official suite unavailable; see logs/suite_compatibility_load_error.log")
