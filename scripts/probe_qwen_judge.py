import os,time,json
os.environ['HF_HUB_OFFLINE']='1'; os.environ['TRANSFORMERS_OFFLINE']='1'
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
SNAP='/c/Users/<USER>/.cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1'
SNAP='C:/Users/<USER>/.cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1'
tok=AutoTokenizer.from_pretrained(SNAP,local_files_only=True)
bnb=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_quant_type='nf4',bnb_4bit_compute_dtype=torch.float16,bnb_4bit_use_double_quant=True)
t0=time.time(); model=AutoModelForCausalLM.from_pretrained(SNAP,local_files_only=True,quantization_config=bnb,device_map={'':'cuda'})
print('loaded',time.time()-t0,'mem',torch.cuda.memory_allocated()/1e9)
msgs=[{'role':'system','content':'你是中文问答判分员，只输出一个JSON数组，不要输出其他文字。'},{'role':'user','content':'请给下面条目判分(score 0/1/2)：[{"jid":"T1","question":"A与B有何不同？","gold_answer":"A用X，B用Y。","candidate_answer":"A用X，B用Y。"}]；输出恰好8键 jid,score,both_sides,difference_correct,hallucinated_or_unsupported,refusal_or_empty,missing_key_points,reason。'}]
prompt=tok.apply_chat_template(msgs,tokenize=False,add_generation_prompt=True)
inp=tok(prompt,return_tensors='pt').to('cuda'); t1=time.time()
out=model.generate(**inp,max_new_tokens=180,do_sample=False)
print('gen',time.time()-t1); print(tok.decode(out[0][inp['input_ids'].shape[1]:],skip_special_tokens=True)[:600])
