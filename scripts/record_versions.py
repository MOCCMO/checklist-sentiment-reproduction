import importlib.metadata as m, subprocess
from common import ROOT
(ROOT/"requirements-lock.txt").write_text(subprocess.check_output([str(ROOT/'.venv/bin/python'),'-m','pip','freeze'],text=True))
names=['torch','transformers','datasets','huggingface_hub','numpy','pandas','scikit-learn','scipy','matplotlib','pytest','psutil','dill']
(ROOT/"environment/package_versions.txt").write_text('\n'.join(f'{n}=={m.version(n)}' for n in names)+'\n')
