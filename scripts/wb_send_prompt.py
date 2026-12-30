# -*- coding: utf-8 -*-
import argparse, pathlib, sys, time, re
sys.path.insert(0, r'C:/Users/<USER>\finagent\scripts')
import _mc4_wb_desktop as D
OUT=pathlib.Path(__file__).resolve().parent
def model_ok(txt):
    ms=re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)', txt)
    if not ms: return False
    label=ms[-1][1].strip()
    return bool(re.search(r'hy4\.1[\s-]*flash', label, re.I)) and 'minimax' not in label.lower() and '均衡' not in label
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--prompt-file',required=True); ap.add_argument('--out',required=True); ap.add_argument('--max-wait',type=int,default=300); ap.add_argument('--model',default='',choices=['','hy4flash','minimax','qwen4','kimi','deepseek'])
    ap.add_argument('--must-contain',default='')
    a=ap.parse_args()
    prompt=pathlib.Path(a.prompt_file).read_text(encoding='utf-8')
    ws=D.find_window(); assert ws, 'no WorkBuddy window'
    w=ws[0]; print('window',w,flush=True)
    D.user32.ShowWindow(w['hwnd'],9); time.sleep(0.5)
    D.user32.SetForegroundWindow(w['hwnd']); time.sleep(0.5)
    w['rect']=D.rect_of(w['hwnd']); print('rect_after_restore',w['rect'],flush=True)
    # new task
    D.click(w['rect'][0]+95, w['rect'][1]+167); time.sleep(2.0)
    if a.model:
        r0=w['rect']
        # home-screen model label/menu (verified 2026-12-27; selecting before new task gets reset by new task)
        D.click(r0[0]+1654, r0[1]+645); time.sleep(0.9)
        # verified 2026-12-27 13:50: home menu rows are ~48 px apart; Hy4.1 flash is 5th row
        rel_opt={'hy4flash':(1380,303),'deepseek':(1380,351),'kimi':(1380,399),'minimax':(1380,447),'qwen4':(1380,495)}
        ox,oy=rel_opt[a.model]
        D.click(r0[0]+ox, r0[1]+oy); time.sleep(1.2)
        print('selected_model_req',a.model,flush=True)
    # click input
    D.click(w['rect'][0]+900, w['rect'][1]+500); time.sleep(0.6)
    D.user32.keybd_event(0x11,0,0,0); time.sleep(0.05); D.key(0x41); D.user32.keybd_event(0x11,0,2,0); time.sleep(0.2)
    D.clip_set(prompt); time.sleep(0.5); D.paste_ctrl_v(); time.sleep(1.5)
    D.screenshot(w['hwnd'], OUT/(pathlib.Path(a.out).stem+'_pasted.png'))
    D.press_enter(); time.sleep(3)
    D.screenshot(w['hwnd'], OUT/(pathlib.Path(a.out).stem+'_sent.png'))
    last=''; stable=0; t0=time.time()
    while time.time()-t0 < a.max_wait:
        time.sleep(8)
        D.activate(w['hwnd']); time.sleep(0.2)
        D.click(w['rect'][0]+1200, w['rect'][1]+700); time.sleep(0.3)
        D.user32.keybd_event(0x11,0,0,0); time.sleep(0.05); D.key(0x41); D.user32.keybd_event(0x11,0,2,0); time.sleep(0.15)
        D.user32.keybd_event(0x11,0,0,0); time.sleep(0.05); D.key(0x43); D.user32.keybd_event(0x11,0,2,0); time.sleep(0.3)
        txt=D.clip_get()
        # clear text selection immediately so WorkBuddy is not left fully highlighted
        D.click(w['rect'][0]+1500, w['rect'][1]+900); time.sleep(0.2)
        print('poll',round(time.time()-t0),'chars',len(txt),'has_jid',('"jid"' in txt or 'jid' in txt),flush=True)
        if txt==last and len(txt)>200 and (not a.must_contain or a.must_contain in txt) and ('已完成' in txt or '已消耗' in txt) and ('correctness' in txt or '"jid"' in txt or '"subqueries"' in txt or '"quotes"' in txt or '"cited_chunk_ids"' in txt or '"abstain"' in txt or '"both_required"' in txt or '"one_question"' in txt or '"fidelity_ok"' in txt or '"no_added_answer"' in txt or '"s1"' in txt or '"text_en"' in txt):
            stable+=1
            if stable>=2:
                ok=model_ok(txt)
                print('stable model_ok',ok, re.findall(r'已消耗\s*\|?\s*([0-9.]+)\s*\|?\s*([^\|\n]+)',txt)[-1:],flush=True)
                if not ok:
                    p=pathlib.Path(a.out)
                    p.with_name(p.stem+'_WRONG_MODEL.md').write_text(txt,encoding='utf-8')
                    print('WRONG_MODEL saved; abort',flush=True); sys.exit(2)
                pathlib.Path(a.out).write_text(txt,encoding='utf-8'); print('saved stable',flush=True); return
        else: stable=0
        last=txt
    pathlib.Path(a.out).write_text(last,encoding='utf-8'); print('TIMEOUT saved',len(last),flush=True)
main()
