#!/usr/bin/env python3
"""Structural preflight only; no source/authentication/access verification."""
import argparse, json, sys
from pathlib import Path


def check(data, stage='analysis'):
    errors=[]
    if not isinstance(data, dict): return ['root must be an object']
    for key in ('case_id','plan_version','source_version'):
        if not isinstance(data.get(key),str) or not data[key].strip(): errors.append(f'missing {key}')
    def index(key, idkey):
        rows=data.get(key)
        if not isinstance(rows,list): errors.append(f'{key} must be a list'); return {}
        result={}
        for row in rows:
            if not isinstance(row,dict) or not isinstance(row.get(idkey),str) or not row[idkey].strip():
                errors.append(f'{key}: missing {idkey}'); continue
            if row[idkey] in result: errors.append(f'{key}: duplicate {row[idkey]}')
            result[row[idkey]]=row
        return result
    coverage=index('coverage','cell_id'); evidence=index('evidence','evidence_id'); claims=index('claims','claim_id')
    def ids(value): return isinstance(value,list) and all(isinstance(v,str) and v.strip() for v in value)
    required=data.get('required_cell_ids')
    if not ids(required) or not required or len(set(required))!=len(required):
        errors.append('required_cell_ids must be nonempty, unique string IDs'); required=[]
    for cid in required:
        row=coverage.get(cid,{})
        if row.get('state')!='COMPLETE': errors.append(f'{cid}: required cell not COMPLETE')
        if not ids(row.get('search_ids')) or not row['search_ids']: errors.append(f'{cid}: missing search log IDs')
        links=row.get('evidence_ids')
        if not ids(links): errors.append(f'{cid}: invalid evidence IDs')
        elif any(eid not in evidence for eid in links): errors.append(f'{cid}: unknown evidence ID')
        # An exhaustive observed zero can legitimately have no adopted evidence.
        if links==[] and row.get('observed_zero') is not True: errors.append(f'{cid}: missing evidence or explicit observed_zero')
    if not claims: errors.append('no claims supplied for audit')
    for cid,row in claims.items():
        if not isinstance(row.get('core'),bool): errors.append(f'{cid}: core must be boolean'); continue
        if not row['core']: continue
        links=row.get('evidence_ids')
        if not ids(links) or not links: errors.append(f'{cid}: missing evidence IDs'); continue
        if any(eid not in evidence for eid in links): errors.append(f'{cid}: unknown evidence ID')
        if not any(evidence.get(eid,{}).get('access_status')=='FULL' for eid in links): errors.append(f'{cid}: no FULL evidence')
        if row.get('status')!='VERIFIED': errors.append(f'{cid}: not VERIFIED')
    if stage=='analysis':
        for key,decision,idkey in [('source_audit','pass','reviewer_id'),('source_approval','approved','approver_id')]:
            rec=data.get(key,{})
            if not isinstance(rec,dict): errors.append(f'{key}: invalid record'); continue
            if rec.get('decision')!=decision: errors.append(f'{key}: not {decision}')
            for ver in ('plan_version','source_version'):
                if rec.get(ver)!=data.get(ver): errors.append(f'{key}: {ver} mismatch')
            for k in (idkey,'timestamp'):
                if not isinstance(rec.get(k),str) or not rec[k].strip(): errors.append(f'{key}: missing {k}')
    return errors


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path);p.add_argument('--stage',choices=['audit','analysis'],default='analysis')
    a=p.parse_args()
    try: data=json.loads(a.input.read_text(encoding='utf-8'))
    except (OSError,ValueError) as e: print(json.dumps({'structural_pass':False,'errors':[str(e)]}));return 1
    errors=check(data,a.stage)
    print(json.dumps({'structural_pass':not errors,'stage':a.stage,'errors':errors,'limitation':'Structure only; does not verify URLs, data, completeness, identity, hashes, or authorization.'},ensure_ascii=False,indent=2))
    return 1 if errors else 0

if __name__=='__main__': sys.exit(main())
