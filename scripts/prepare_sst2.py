import hashlib
from collections import Counter
import pandas as pd
from datasets import load_dataset
from common import write_json,ROOT
d=load_dataset('glue','sst2',split='validation')
df=pd.DataFrame({'sentence':d['sentence'],'label':d['label']}); df.to_csv(ROOT/'data/processed/sst2_validation.csv',index=False)
hashes=[hashlib.sha256(x.encode()).hexdigest() for x in d['sentence']]
h=hashlib.sha256('\n'.join(f'{x}\t{y}' for x,y in zip(d['sentence'],d['label'])).encode()).hexdigest()
write_json('data/manifests/sst2_manifest.json',{"dataset":"nyu-mll/glue","config":"sst2","split":"validation","fingerprint":d._fingerprint,"number_of_samples":len(d),"label_distribution":dict(Counter(map(str,d['label']))),"text_sha256":hashes,"stable_split_sha256":h})
