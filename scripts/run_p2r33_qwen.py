# -*- coding: utf-8 -*-
import os,json,re,pathlib,time
os.environ['HF_HUB_OFFLINE']='1'; os.environ['TRANSFORMERS_OFFLINE']='1'
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
SNAP='C:/Users/<USER>/.cache/huggingface/hub/models--Qwen--Qwen2.5-3B-Instruct/snapshots/aa8e72537993ba99e69dfaafa59ed015b17504d1'
tok=AutoTokenizer.from_pretrained(SNAP,local_files_only=True)
model=AutoModelForCausalLM.from_pretrained(SNAP,local_files_only=True,dtype=torch.float16,device_map={'':'cuda'})
model.eval()
sysp='你是严格的中文问答判分员。只输出一个数字（0、1 或 2），不要输出任何其他文字、标点或解释。'
def build_user(it):
    return ("评分标准：2=同时覆盖比较两侧核心结论与关键差异/关系，与gold等价；允许context支持且不矛盾的额外细节；无编造/矛盾。1=只覆盖一侧、遗漏关键差异或重要限定，或少量无依据附加说法但方向未错；无实质矛盾。0=方向错误、与gold或context矛盾、编造context与gold均不支持的事实/名称、无关、拒答或空白。\n"
            f"问题：{it['question']}\n参考gold：{it['gold_answer']}\n生成时context：{json.dumps(it['context'],ensure_ascii=False)}\n候选答案：{it['candidate_answer']}\n只输出一个数字：")
SETS=[
 ('P2R21','p2r21_judge_prompts/p2r21_judge_ctx_new_{bi}.md','p2r17c_jid_map.json'),
 ('P2R23C','p2r23c_judge_prompts/p2r23c_judge_{bi}.md','p2r23c_jid_map.json'),
 ('P2R25','p2r25_judge_prompts/p2r25_judge_{bi}.md','p2r25_jid_map.json'),
]
out={'meta':{'model':'Qwen2.5-3B-Instruct','snapshot':'aa8e72537993ba99e69dfaafa59ed015b17504d1','dtype':'float16','device':'cuda','batch':1,'do_sample':False,'max_new_tokens':4,'template_hash':'fixed'},'datasets':{}}
t_all=time.time(); tok_lens=[]
for name,pat,jmf in SETS:
    jm={x['jid']:x for x in json.load(open(jmf,encoding='utf-8'))['mapping']}
    items=[]
    for bi in range(1,11):
        t=pathlib.Path(pat.format(bi=bi)).read_text(encoding='utf-8'); items+=json.loads(t.split('待判条目：',1)[1])
    res=[]; t0=time.time()
    for idx,it in enumerate(items,1):
        j=jm[it['jid']]
        msgs=[{'role':'system','content':sysp},{'role':'user','content':build_user(it)}]
        prompt=tok.apply_chat_template(msgs,tokenize=False,add_generation_prompt=True)
        inp=tok(prompt,return_tensors='pt').to('cuda'); n_tok=int(inp['input_ids'].shape[1]); tok_lens.append(n_tok)
        assert n_tok<32768,(name,it['jid'],n_tok)
        with torch.no_grad():
            g=model.generate(**inp,max_new_tokens=4,do_sample=False)
        raw=tok.decode(g[0][inp['input_ids'].shape[1]:],skip_special_tokens=True).strip()
        m=re.fullmatch(r'[012]',raw); score=int(m.group()) if m else None
        res.append({'dataset':name,'jid':it['jid'],'pid':j['pid'],'arm':j['arm'],'raw':raw,'score':score,'n_tokens':n_tok})
        if idx%25==0: print(name,idx,'/',len(items),'elapsed',round(time.time()-t0,1),flush=True)
    out['datasets'][name]={'n':len(res),'n_valid':sum(1 for x in res if x['score'] is not None),'n_na':sum(1 for x in res if x['score'] is None),'items':res}
    print(name,'done',len(res),'valid',out['datasets'][name]['n_valid'],'time',round(time.time()-t0,1),flush=True)
out['meta']['token_min']=min(tok_lens); out['meta']['token_median']=sorted(tok_lens)[len(tok_lens)//2]; out['meta']['token_max']=max(tok_lens); out['meta']['total_time_s']=round(time.time()-t_all,1)
json.dump(out,open('p2r33_qwen_scores.json','w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('ALL_DONE',out['meta'],flush=True)
