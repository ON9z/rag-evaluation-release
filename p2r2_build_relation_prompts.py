# -*- coding: utf-8 -*-
import json, pathlib, hashlib
OUT = pathlib.Path('.')
D = OUT / 'p2r2_relation_prompts'; D.mkdir(exist_ok=True)
data = json.load(open('p2r2_relation_sample.json', encoding='utf-8'))
items = data['pairs']
head = (
    '你是论文配对关联审查员。下面每条给出同一检索主题下的两篇论文标题与摘要。'
    '请判断这两篇论文之间是否存在**具体的、可核验的研究关联**，足以自然地提出一个必须同时使用两篇摘要事实才能完整回答的单一问题。\n'
    '判定 standard：\n'
    '- related=true 仅当两篇共享同一具体任务/问题/方法机制/评价对象，且能说清一个实质性连接（例如：解决同一问题的不同机制、同一任务上的互补方法、同一评测对象的不同诊断、彼此直接比较/对比）。\n'
    '- related=false 若只是同属一个大领域/宽泛主题（如都关于多模态、RAG、长文本、LLM评估），或仅共享通用术语/模型名，或只能机械并列成“两篇各自做了什么”，或一篇文章只是另一篇的背景/动机。\n'
    '- 不要因为都使用大模型、都做评测、都提同一模型名就判 true；必须有具体技术连接。\n'
    '- connection 用一句话（<=80中文）说明实质连接；related=false 时写“无具体连接”。\n'
    '只输出一个 ```json 代码块，数组对象：{"pair_id":"P2R2C0001","related":true/false,"connection":"...","reason":"<=50字"}。不要输出解释或代码块外文字。\n\n'
    '下面是被审 pair：\n'
)
files = []
B = 15
for bi in range(0, len(items), B):
    part = items[bi:bi + B]
    rows = []
    for x in part:
        rows.append(
            f"===== {x['pair_id']} =====\n[TITLE1] {x['A_title']}\n[TEXT1]\n{x['A_text']}\n\n"
            f"[TITLE2] {x['B_title']}\n[TEXT2]\n{x['B_text']}\n"
        )
    txt = head + '\n'.join(rows)
    p = D / f'p2r2_relation_prompt_{bi // B + 1}.md'
    p.write_text(txt, encoding='utf-8'); files.append(p)
print('items', len(items), 'batches', len(files))
print('prompt_head_sha', hashlib.sha256(head.encode('utf-8')).hexdigest()[:16])
json.dump({'n_items': len(items), 'batch_size': B, 'n_batches': len(files),
           'prompt_head_sha256': hashlib.sha256(head.encode('utf-8')).hexdigest()},
          open('p2r2_relation_prompts_meta.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
