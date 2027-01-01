# -*- coding: utf-8 -*-
"""Verify this release package against MANIFEST.json, exclusions, PII, and secret patterns."""
import hashlib, json, os, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
MAN=ROOT/'MANIFEST.json'
FORBIDDEN=["/.git","generated_factors","evals/frozen","evals/pilot_v6","evals/replays/","_rawseries_","beta_api_keys.json","beta_invites.json","market_data.db","minute_bars.db",".env.local","evidence-20260919-oss-scan.md","/_no-team/","pub_date-backfill-","a132-moneyflow-null-rows","w48-undo-","composed_dualpath_","tasks_v.csv"]
BAD_SUFFIX={".db",".sqlite",".sqlite3",".parquet",".feather",".npz",".npy",".pkl",".pickle",".pt",".pth",".bin",".docx",".pdf",".zip",".gz",".png",".jpg",".jpeg"}
SECRET_RX=[re.compile(r"(?i)\b(?:DEEPSEEK|QWEN|OPENAI|EM|HITHINK|ITICK|TUSHARE|ZZSHARE|FEISHU|DINGTALK|SERVERCHAN|SMTP|TQ)_(?:API_KEY|TOKEN|SECRET|PASS|PASSWORD|WEBHOOK|APP_ID|SENDKEY)[ \t]*=[ \t]*([^\s#]*)"),re.compile(r"\bsk-[A-Za-z0-9]{16,}"),re.compile(r"\bfak_[A-Za-z0-9_\-]{10,}"),re.compile(r"\bghp_[A-Za-z0-9]{20,}"),re.compile(r"\bAKIA[0-9A-Z]{16}\b"),re.compile(r"(?i)Bearer\s+([A-Za-z0-9_\-\.]{20,})"),re.compile(r"(?i)(?:key|secret|token)[^\n]{0,40}?\b([0-9a-f]{32})\b")]
PII_RX=[re.compile(r"(?i)Users[\\/]+35776"),re.compile(r"(?i)Users[\\/]+357(?![0-9])"),re.compile(r"(?i)Users[\\/]+35(?![0-9])"),re.compile(r"(?<![0-9])35776(?![0-9])"),re.compile(r"(?i)\bON9z\b"),re.compile(r"(?i)on9zai"),re.compile(r"LAPTOP-9OPQ2E7N")]
def placeholder(v):
    v=v.strip().strip('"').strip("'").lower()
    if not v or v.startswith("<") or "your_" in v or "example" in v or "placeholder" in v or v in {"none","null"}: return True
    if any(x in v for x in ("***","...","`","):","os.getenv","getenv","not_a_real","probe","test_","redacted")): return True
    return v.startswith(("n.","self.","__","config.","settings.")) or v in {")",";","''",'""'}
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def main():
    errs=[]; actual=[]
    if not MAN.exists(): print('FAIL no manifest'); return 1
    m=json.loads(MAN.read_text(encoding='utf-8'))
    for r,dirs,files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != '.git']
        for f in files:
            p=Path(r)/f; rel=p.relative_to(ROOT).as_posix(); low=rel.lower()
            if rel=='MANIFEST.json': continue
            for t in FORBIDDEN:
                if t.lower() in low: errs.append('forbidden '+rel)
            for rx in PII_RX:
                if rx.search(rel): errs.append('PII filename '+rel); break
            if low.endswith('.secret') or (re.search(r'(^|/)\.env($|\.)',low) and not low.endswith('.env.example')): errs.append('secret-like '+rel)
            if p.suffix.lower() in BAD_SUFFIX: errs.append('bad suffix '+rel)
            actual.append((rel,p.stat().st_size,sha(p)))
            if rel=='verify.py': continue
            if p.stat().st_size>8_000_000: continue
            try: raw=p.read_bytes()
            except Exception: continue
            if b'\x00' in raw[:4096]: continue
            try: txt=raw.decode('utf-8')
            except Exception: continue
            for rx in SECRET_RX:
                for mm in rx.finditer(txt):
                    val=mm.group(1) if mm.groups() else mm.group(0)
                    if mm.groups() and placeholder(val): continue
                    errs.append('secret pattern '+rel); break
            pii_txt=re.sub(r'https?://github\.com/ON9z','',txt,flags=re.I)
            for rx in PII_RX:
                if rx.search(pii_txt): errs.append('PII '+rel); break
    mf={x['path']:x for x in m['files']}; af={x[0]:x for x in actual}
    if set(mf)!=set(af): errs.append(f'set mismatch missing={len(set(mf)-set(af))} extra={len(set(af)-set(mf))}')
    for k,a in af.items():
        b=mf.get(k)
        if b and (b['bytes']!=a[1] or b['sha256']!=a[2]): errs.append('hash mismatch '+k)
    print(json.dumps({'ok':not errs,'package':m.get('package') or ROOT.name,'files':len(actual),'bytes':sum(x[1] for x in actual),'errors':errs[:30],'error_count':len(errs)},ensure_ascii=False,indent=2))
    return 0 if not errs else 1
if __name__=='__main__': sys.exit(main())
