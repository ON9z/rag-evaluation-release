import json,hashlib,pathlib
S='C:/Users/<USER>/.cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1'
files=['p2r33_prereg.md','p2r21_results.json','p2r23c_results.json','p2r25_results.json','p2r17c_jid_map.json','p2r23c_jid_map.json','p2r25_jid_map.json']
h={f:hashlib.sha256(open(f,'rb').read()).hexdigest() for f in files}
for f,pre in [('config.json','eed00b17'),('model.safetensors.index.json','bc8aaa0c'),('tokenizer.json','c0382117'),('model-00001-of-00002.safetensors','67347b23'),('model-00002-of-00002.safetensors','a40d941d')]:
 assert hashlib.sha256((pathlib.Path(S)/f).read_bytes()).hexdigest().startswith(pre),f
for pat in ['p2r21_judge_prompts/p2r21_judge_ctx_new_*.md','p2r23c_judge_prompts/p2r23c_judge_*.md','p2r25_judge_prompts/p2r25_judge_*.md']:
 for p in sorted(pathlib.Path('.').glob(pat)): h[str(p).replace('\\','/')]=hashlib.sha256(p.read_bytes()).hexdigest()
assert not pathlib.Path('p2r33_qwen_scores.json').exists()
json.dump({'checks':{'ok':True,'protected_hashes':h},'pass':True},open('p2r33_preflight.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print('preflight ok',len(h))
