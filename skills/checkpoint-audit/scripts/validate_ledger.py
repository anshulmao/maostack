#!/usr/bin/env python3
import json, sys
from pathlib import Path

def check(data):
    errors=[]
    def err(text): errors.append(text)
    def nonempty(x): return isinstance(x,str) and bool(x.strip())
    def strings(x): return isinstance(x,list) and all(nonempty(v) for v in x)
    if not isinstance(data,dict): return ["ledger must be an object"]
    if not nonempty(data.get("checkpoint")): err("missing checkpoint")
    if not strings(data.get("limitations")): err("limitations must be a list of nonempty strings")
    cases=data.get("cases")
    findings=data.get("findings")
    if not isinstance(cases,list): err("cases must be an array"); cases=[]
    if not isinstance(findings,list): err("findings must be an array"); findings=[]
    seen={}
    for i,c in enumerate(cases):
        if not isinstance(c,dict): err(f"case {i} must be an object"); continue
        name=c.get("id")
        for k in ("id","surface","setup","expected","observed","environment"):
            if not nonempty(c.get(k)): err(f"case {i}: missing {k}")
        if nonempty(name):
            if name in seen: err(f"duplicate case ID {name}")
            seen[name]=c.get("status")
        st=c.get("status")
        if st not in ("pass","fail","blocked","not_run"): err(f"case {i}: invalid status")
        evidence=c.get("evidence")
        if not strings(evidence) or (st in ("pass","fail") and not evidence): err(f"case {i}: invalid/missing evidence")
    fids=set()
    for i,f in enumerate(findings):
        if not isinstance(f,dict): err(f"finding {i} must be an object"); continue
        for k in ("id","impact","expected","observed","patch_direction","acceptance_test","owner_lane"):
            if not nonempty(f.get(k)): err(f"finding {i}: missing {k}")
        key=f.get("id")
        if nonempty(key):
            if key in fids: err(f"duplicate finding ID {key}")
            fids.add(key)
        if f.get("priority") not in ("P0","P1","P2","P3"): err(f"finding {i}: invalid priority")
        if f.get("confidence") not in ("high","medium","low"): err(f"finding {i}: invalid confidence")
        classification=f.get("classification")
        if classification not in ("confirmed_user_path","confirmed_test_artifact","hypothesis"): err(f"finding {i}: invalid classification")
        for k in ("repro","case_ids","evidence"):
            if not strings(f.get(k)): err(f"finding {i}: {k} must be list of nonempty strings")
        if not f.get("repro"): err(f"finding {i}: missing repro")
        ids=f.get("case_ids")
        if strings(ids):
            for ref in ids:
                if ref not in seen: err(f"finding {i}: unknown case ID {ref}")
            if classification != "hypothesis" and (not any(seen.get(ref) in ("pass","fail") for ref in ids) or not f.get("evidence")): err(f"finding {i}: confirmed claim needs executed case and evidence")
    return errors

def main():
    if len(sys.argv)!=2:
        print("Usage: validate_ledger.py LEDGER.json",file=sys.stderr); return 2
    try: data=json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError,ValueError) as e: print(e,file=sys.stderr); return 2
    errors=check(data)
    if errors:
        for e in errors: print(e,file=sys.stderr)
        return 1
    print(f"Valid ledger: {len(data['cases'])} cases, {len(data['findings'])} findings")
    return 0
if __name__=="__main__": raise SystemExit(main())
