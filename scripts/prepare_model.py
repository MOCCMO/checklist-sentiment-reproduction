from huggingface_hub import HfApi
from common import MODEL_ID,write_json
i=HfApi().model_info(MODEL_ID,files_metadata=True)
files={x.rfilename:x.size for x in i.siblings if x.rfilename.endswith('.safetensors')}
write_json('environment/model_manifest.json',{"model_id":MODEL_ID,"revision":i.sha,"license":i.card_data.get('license') if i.card_data else None,"safetensors_files":files,"safetensors_total_bytes":sum(files.values()),"labels":{"NEGATIVE":0,"POSITIVE":1},"device":"cpu","max_batch_size":32})
print(i.sha,files)
