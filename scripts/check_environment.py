import json, os, platform, shutil, subprocess
from common import ROOT, write_json
assert (ROOT/"environment/cloud_resources.txt").exists()
def tree_bytes(path):
    return sum(p.stat().st_size for p in path.rglob('*') if p.is_file()) if path.exists() else 0

tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).split(b'\0')
tracked_bytes = sum((ROOT / p.decode()).stat().st_size for p in tracked if p and (ROOT / p.decode()).is_file())
r={"cpu_count":os.cpu_count(),"memory_available_bytes":__import__('psutil').virtual_memory().available,"disk_available_bytes":shutil.disk_usage(ROOT).free,"python":platform.python_version(),"gpu":False,"virtual_environment_bytes":tree_bytes(ROOT/'.venv'),"git_tracked_bytes":tracked_bytes,"limits":{"virtual_environment_bytes":8_000_000_000,"minimum_disk_available_bytes":10_000_000_000,"git_tracked_bytes":100_000_000}}
write_json("environment/resource_gate.json",r)
if r["disk_available_bytes"]<10_000_000_000: raise SystemExit("resource gate failed: less than 10 GB free disk")
if r["virtual_environment_bytes"]>8_000_000_000: raise SystemExit("resource gate failed: virtual environment exceeds 8 GB")
if r["git_tracked_bytes"]>100_000_000: raise SystemExit("resource gate failed: Git delivery exceeds 100 MB")
print(r)
