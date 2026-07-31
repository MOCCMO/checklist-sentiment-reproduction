import hashlib, json, os, sys, types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL_ID = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"

def write_json(path, obj):
    path = ROOT / path; path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")

def sha256(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for b in iter(lambda:f.read(1<<20),b""): h.update(b)
    return h.hexdigest()

def load_suite():
    sys.path.insert(0,str(ROOT/"upstream/checklist"))
    for mod, name in [("checklist.viewer.test_summarizer","TestSummarizer"),("checklist.viewer.suite_summarizer","SuiteSummarizer")]:
        m=types.ModuleType(mod); setattr(m,name,type(name,(),{})); sys.modules[mod]=m
    import dill
    return dill.load(open(ROOT/"upstream/checklist/release_suites/extracted/sentiment_suite.pkl","rb"))

def model_revision():
    return json.loads((ROOT/"environment/model_manifest.json").read_text())["revision"]

def load_model():
    from transformers import AutoModelForSequenceClassification, AutoTokenizer
    rev=model_revision()
    tok=AutoTokenizer.from_pretrained(MODEL_ID,revision=rev)
    model=AutoModelForSequenceClassification.from_pretrained(MODEL_ID,revision=rev,use_safetensors=True)
    model.to("cpu").eval()
    return tok,model

def predict(texts,tok,model,batch=32):
    import numpy as np, torch
    if isinstance(texts,str): texts=[texts]
    probs=[]
    with torch.inference_mode():
        for i in range(0,len(texts),batch):
            x=tok(texts[i:i+batch],padding=True,truncation=True,return_tensors="pt")
            probs.extend(torch.softmax(model(**x).logits,dim=-1).cpu().numpy())
    p=np.asarray(probs); return p.argmax(1),p
