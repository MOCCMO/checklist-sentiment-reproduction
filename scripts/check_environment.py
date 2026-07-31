import json, os, platform, shutil
from common import ROOT, write_json
assert (ROOT/"environment/cloud_resources.txt").exists()
r={"cpu_count":os.cpu_count(),"memory_available_bytes":__import__('psutil').virtual_memory().available,"disk_available_bytes":shutil.disk_usage(ROOT).free,"python":platform.python_version(),"gpu":False,"observed_environment_bytes":sum(p.stat().st_size for p in (ROOT/'.venv').rglob('*') if p.is_file()) if (ROOT/'.venv').exists() else 0}
write_json("environment/resource_gate.json",r)
if r["memory_available_bytes"]<6e9 or r["disk_available_bytes"]<8e9: raise SystemExit("resource gate failed")
if r["observed_environment_bytes"]>4_000_000_000: raise SystemExit("resource gate failed: resolved CPU inference environment exceeds 4 GB")
print(r)
