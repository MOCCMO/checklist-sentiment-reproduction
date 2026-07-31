"""Execute the unmodified official suite; never regenerates cases."""
import pandas as pd
from common import ROOT,load_model,load_suite,predict
s=load_suite(); tok,model=load_model(); rows=[]
def pred(x): return predict(x,tok,model)
for name,test in s.tests.items():
    test.run(pred, overwrite=True)
    raise NotImplementedError("Compatibility result extraction must be audited before use")
pd.DataFrame(rows).to_csv(ROOT/'results/checklist_case_results.csv',index=False)
