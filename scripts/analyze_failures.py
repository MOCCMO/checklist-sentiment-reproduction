import pandas as pd
from common import ROOT
p=ROOT/'results/checklist_case_results.csv'
if not p.exists(): raise SystemExit('case results unavailable; failure analysis stopped')
df=pd.read_csv(p); df[df.passed==False].to_csv(ROOT/'results/checklist_failures.csv',index=False)
