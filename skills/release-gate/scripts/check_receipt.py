#!/usr/bin/env python3
"""Check a release receipt for internal identity and status consistency; no network calls."""
import json,re,sys
from pathlib import Path
def evaluate(d):
    if not isinstance(d,dict): raise ValueError("receipt must be an object")
    for k in ("approved_head","merged_head","production_sha"):
        if not isinstance(d.get(k),str) or not re.fullmatch(r"[a-fA-F0-9]{40}|[a-fA-F0-9]{64}",d[k]): raise ValueError(f"{k}: full SHA required")
    if not isinstance(d.get("tree_verified"),bool): raise ValueError("tree_verified must be boolean")
    if d.get("production_status") not in ("READY","BUILDING","ERROR","UNKNOWN"): raise ValueError("invalid production status")
    checks=d.get("checks"); links=d.get("source_links");limits=d.get("limitations")
    if not isinstance(checks,list) or not all(isinstance(c,dict) and isinstance(c.get("name"),str) and c["name"].strip() and c.get("status") in ("success","failure","skipped","cancelled","pending") for c in checks): raise ValueError("invalid checks")
    if not isinstance(links,list) or not links or not all(isinstance(v,str) and v.strip() for v in links): raise ValueError("source_links required")
    if not isinstance(limits,list) or not all(isinstance(v,str) and v.strip() for v in limits): raise ValueError("limitations must be an array")
    exact=d["production_sha"].lower()==d["merged_head"].lower()
    live=d["production_status"]=="READY" and d["tree_verified"] and (exact or d.get("descendant_verified") is True)
    passed=sum(c["status"]=="success" for c in checks)
    return {"receipt_consistent":True,"production_matches_merge_exactly":exact,"production_verified_by_receipt":live,"checks_passed":passed,"checks_total":len(checks),"all_checks_green":bool(checks) and passed==len(checks),"note":"Consistency only; independently verify evidence, authorization and ancestry."}
def main():
    if len(sys.argv)!=2: print("Usage: check_receipt.py RECEIPT.json",file=sys.stderr);return 2
    try: result=evaluate(json.loads(Path(sys.argv[1]).read_text()))
    except (OSError,ValueError,TypeError) as e: print(e,file=sys.stderr);return 1
    print(json.dumps(result,indent=2));return 0 if result["production_verified_by_receipt"] and result["all_checks_green"] else 3
if __name__=="__main__": raise SystemExit(main())
