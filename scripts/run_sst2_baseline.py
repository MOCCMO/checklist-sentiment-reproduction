import json,time,resource
import pandas as pd
from sklearn.metrics import accuracy_score,precision_recall_fscore_support,confusion_matrix,ConfusionMatrixDisplay
import matplotlib.pyplot as plt
from common import ROOT,load_model,predict,write_json
df=pd.read_csv(ROOT/'data/processed/sst2_validation.csv'); tok,m=load_model(); start=time.perf_counter(); pred,p=predict(df.sentence.tolist(),tok,m); elapsed=time.perf_counter()-start
df['prediction']=pred; df['negative_score']=p[:,0]; df['positive_score']=p[:,1]; df.to_csv(ROOT/'results/sst2_predictions.csv',index=False)
pr,re,f1,_=precision_recall_fscore_support(df.label,pred,average='macro',zero_division=0); cm=confusion_matrix(df.label,pred)
metrics={"number_of_samples":len(df),"accuracy":accuracy_score(df.label,pred),"macro_precision":pr,"macro_recall":re,"macro_f1":f1,"confusion_matrix":cm.tolist(),"inference_seconds":elapsed,"samples_per_second":len(df)/elapsed,"peak_memory_mb":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024,"validation_tuning":False}
write_json('results/sst2_baseline_metrics.json',metrics); ConfusionMatrixDisplay(cm,display_labels=['NEGATIVE','POSITIVE']).plot();plt.tight_layout();plt.savefig(ROOT/'figures/sst2_confusion_matrix.png',dpi=160); print(metrics)
