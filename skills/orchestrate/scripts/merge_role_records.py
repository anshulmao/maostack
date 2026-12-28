#!/usr/bin/env python3
"""Dry-run blend of current role records and verified observations. Writes JSON to stdout only."""
import argparse,json
from pathlib import Path

def merge(existing, incoming):
    result=[dict(x) for x in existing]
    def key(r):
        employer,listing=r.get("employer"),r.get("listing_id")
        if not all(isinstance(v,str) and v.strip() for v in (employer,listing)): raise ValueError("employer and listing_id must be nonempty strings")
        return employer.strip().casefold(),listing.strip()
    idx={}
    for r in result:
        k=key(r)
        if k in idx: raise ValueError(f"duplicate existing role: {k}")
        idx[k]=r
    for obs in incoming:
        k=key(obs); state=obs.get("listing_state")
        if state not in ("open","closed","unverified"): raise ValueError("invalid listing_state")
        verified=bool(obs.get("official_source") and obs.get("checked_at"))
        if state in ("open","closed") and not verified: raise ValueError("open/closed requires official_source and checked_at")
        r=idx.get(k)
        if r is None:
            r={"employer":obs["employer"],"listing_id":obs["listing_id"],"application_status":"not_applied"};result.append(r);idx[k]=r
        for field in ("title","location","apply_url","official_source","checked_at","fit","gaps"):
            if field in obs and obs[field] is not None: r[field]=obs[field]
        # Unverified observations don't falsely close/reopen a previously verified listing.
        if state!="unverified" or "listing_state" not in r: r["listing_state"]=state
        r["last_observation_state"]=state
    return result

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("existing");ap.add_argument("observations");a=ap.parse_args()
    try:
        old=json.loads(Path(a.existing).read_text()); new=json.loads(Path(a.observations).read_text())
        if not isinstance(old,list) or not isinstance(new,list): raise ValueError("inputs must be arrays")
        print(json.dumps(merge(old,new),indent=2,ensure_ascii=False))
    except (ValueError,OSError,TypeError,AttributeError) as e: ap.error(str(e))
if __name__=="__main__": main()
