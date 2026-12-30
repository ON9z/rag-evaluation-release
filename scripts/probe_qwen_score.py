import os,time,json,re
os.environ['HF_HUB_OFFLINE']='1'; os.environ['TRANSFORMERS_OFFLINE']='1'
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
SNAP='C:/Users/<USER>/.cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1'
tok=AutoTokenizer.from_pretrained(SNAP,local_files_only=True)
model=AutoModelForCausalLM.from_pretrained(SNAP,local_files_only=True,dtype=torch.float16,device_map={'':'cuda'})
t=open('p2r25_judge_prompts/p2r25_judge_1.md',encoding='utf-8').read(); arr=json.loads(t.split('待判条目：',1)[1]); it=arr[0]
sys='你是严格的中文问答判分员。只输出一个数字（0、1 或 2），不要输出任何其他文字、标点或解释。'
usr=f"评分标准：2=同时覆盖比较两侧核心结论与关键差异/关系，与gold等价；允许context支持且不矛盾的额外细节；无编造/矛盾。1=只覆盖一侧、遗漏关键差异或重要限定，或少量无依据附加说法但方向未错；无实质矛盾。0=方向错误、与gold或context矛盾、编造context与gold均不支持的事实/名称、无关、拒答或空白。\n问题：{it['question']}\n参考gold：{it['gold_answer']}\n生成时context：{json.dumps(it['context'],ensure_ascii=False)}\n候选答案：{it['candidate_answer']}\n只输出一个数字："
msgs=[{'role':'system','content':sys},{'role':'user','content':usr}]
prompt=tok.apply_chat_template(msgs,tokenize=False,add_generation_prompt=True); inp=tok(prompt,return_tensors='pt').to('cuda'); t0=time.time()
out=model.generate(**inp,max_new_tokens=6,do_sample=False)
print('time',time.time()-t0,'out:',repr(tok.decode(out[0][inp['input_ids'].shape[1]:],skip_special_tokens=True)))
