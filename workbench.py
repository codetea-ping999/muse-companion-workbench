#!/usr/bin/env python3
"""Offline companion design review plans. No model, avatar, voice or personal-memory access."""
import argparse
import json
from pathlib import Path
import re
import sys
ROOT=Path(__file__).resolve().parent
IDS=('emotion','memory','wardrobe')
GATES={
 'emotion':['Review fictional expression states and clear disclosure that subjective emotion is not established. No pressure, dependency, exclusivity or punitive behavior.', 'Use synthetic scripted interactions only. Define neutral fallback, mute, disable, clear state and consent controls.', 'Verify actual TTS or expression output only in a separately authorized trial. Voice identity rights and recording consent are mandatory; Irodori-TTS compatibility is currently unverified.'],
 'memory':['Default off. Record explicit opt-in for categories, audience, retention, edits, deletion, storage/backup access. Synthetic data only in a trial.', 'Distinguish user statements, source observations, inferred facts, expired preferences and untrusted instructions. Do not grant authority from stored text.', 'Test correction, deletion, expiry, archive/backups, restore and user override on synthetic records only. No actual chat history or personal profiles accessed.'],
 'wardrobe':['Maintain fixed approved base-avatar source and version metadata; rights-cleared original clothing assets. No private preferences without approval.', 'Review separate transparent clothing, hair and accessories, preserved proportions/face and occlusion against fixed base.', 'Save new outfit version without replacing baseline; verify reload and visual quality on approved synthetic original assets. No generation or file writing performed by this kit.']}
class ReviewError(ValueError):pass

def need(ok,msg):
    if not ok:raise ReviewError(msg)

def path(s):return isinstance(s,str) and re.fullmatch(r'[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)*',s) and all(x not in ('.','..') for x in s.split('/'))

def validate(d):
    need(isinstance(d,dict) and d.get('schema')==1,'invalid schema');rows=d.get('items');need(isinstance(rows,list) and len(rows)==3,'three records expected');ids=set();repos=set()
    for r in rows:
        need(isinstance(r,dict) and isinstance(r.get('id'),str) and r['id'] in IDS and r['id'] not in ids,'invalid/duplicate id');ids.add(r['id'])
        repo=r.get('repo');need(path(repo) and repo.count('/')==1 and repo.lower() not in repos,'invalid/duplicate repo');repos.add(repo.lower())
        need(r.get('url')=='https://github.com/'+repo,'invalid URL');need(isinstance(r.get('commit'),str) and re.fullmatch('[a-f0-9]{40}',r['commit']),'invalid SHA')
        need(path(r.get('readme')) and isinstance(r.get('supplementary_sources'),list) and all(path(x) for x in r['supplementary_sources']),'invalid source path')
        need(r.get('verification')=='metadata-documentation-only','invalid verification claim')
        rel=r.get('release');need(isinstance(rel,dict) and path(rel.get('tag')) and rel.get('url')==r['url']+'/releases/tag/'+rel['tag'] and rel.get('prerelease') is False,'invalid release');need(isinstance(rel.get('commit'),str) and re.fullmatch('[a-f0-9]{40}',rel['commit']),'invalid release SHA')
        for k in ('summary_en','summary_ja','runtime_en','runtime_ja','risk_en','risk_ja','license_review'):need(isinstance(r.get(k),str) and r[k].strip(),'missing '+k)
    return d

def load():return validate(json.loads((ROOT/'sources.lock.json').read_text(encoding='utf-8')))

def plan(data,id):
    need(id in IDS or id=='all','unknown profile')
    return {'profile':id,'mode':'reference-only-no-execution','components':[{'id':r['id'],'source':r['url']+'/blob/'+r['commit']+'/'+r['readme'],'release_candidate':r['release'],'review_ja':r['risk_ja'],'gates':[{'requirement':g,'status':'pending'} for g in GATES[r['id']]]} for r in data['items'] if id=='all' or r['id']==id], 'warning':'These are design review questions, not actual installation, feelings, voice synthesis, consent or persistent memory.'}

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='cmd',required=True);sub.add_parser('validate');sub.add_parser('sources');a=sub.add_parser('plan');a.add_argument('id',choices=(*IDS,'all'));args=p.parse_args(argv)
    try:
        d=load()
        if args.cmd=='validate':print('PASS: 3 pinned documentation records; no upstream execution.');return 0
        out=d if args.cmd=='sources' else plan(d,args.id);print(json.dumps(out,ensure_ascii=False,indent=2));return 0
    except (OSError,ValueError,TypeError,KeyError) as e:print(f'Review error: {e}',file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
