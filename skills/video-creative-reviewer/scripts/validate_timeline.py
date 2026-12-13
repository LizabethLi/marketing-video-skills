#!/usr/bin/env python3
"""Validate the simple shared frame-clock contract, not creative/factual quality."""
import argparse, json, sys
from pathlib import Path

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('timeline',type=Path);ap.add_argument('--assets',type=Path)
    args=ap.parse_args();t=json.loads(args.timeline.read_text(encoding='utf-8'))
    issues=[]
    def check(ok,msg):
        if not ok: issues.append(msg)
    def integer(x):return type(x) is int
    fps=t.get('fps');n=t.get('duration_frames')
    for field in ('fps','duration_frames','width','height'):
        x=t.get(field);check(integer(x) and x>0,f'{field} must be a positive integer')
    if issues: print(json.dumps({'status':'fail','issues':issues},indent=2));return 1
    assets=None;claims=None
    if args.assets:
        m=json.loads(args.assets.read_text(encoding='utf-8'));assets={a['id'] for a in m.get('assets',[])};claims={a['id'] for a in m.get('claims',[])}
        check(len(assets)==len(m.get('assets',[])),'Duplicate asset IDs')
        check(len(claims)==len(m.get('claims',[])),'Duplicate claim IDs')
        for a in m.get('assets',[]):
            check(a.get('status') in {'verified','user-provided','planned','unavailable','illustrative'},f"Invalid status: {a.get('id')}")
            check(bool(a.get('source')),f"Missing asset source: {a.get('id')}")
        for c in m.get('claims',[]):
            for a in c.get('evidence',[]): check(a in assets,f"Unknown claim evidence: {c['id']} → {a}")
    scenes={};prev=0
    def valid_range(s,e):return integer(s) and integer(e) and 0<=s<e<=n
    for x in t.get('scenes',[]):
        k=x.get('id');s=x.get('start_frame');e=x.get('end_frame')
        check(isinstance(k,str) and bool(k) and k not in scenes,f'Invalid/duplicate scene ID: {k}')
        check(valid_range(s,e),f'{k}: invalid frame interval');check(s==prev,f'{k}: scene gap/overlap before {s}, expected {prev}')
        if valid_range(s,e) and isinstance(k,str):scenes[k]=(s,e);prev=e
        if assets is not None:
            for a in x.get('asset_ids',[]):check(a in assets,f'{k}: unknown asset {a}')
        if claims is not None:
            for c in x.get('feature_ids',[]):check(c in claims,f'{k}: unknown feature/claim {c}')
    check(bool(scenes),'No scenes');check(prev==n,'Scenes do not span exact duration')
    prev=0;ids=set();voice=[]
    for x in t.get('narration_segments',[]):
        k=x.get('id');s=x.get('start_frame');e=x.get('end_frame');sc=x.get('scene_id')
        check(isinstance(k,str) and bool(k) and k not in ids,f'Invalid/duplicate narration ID: {k}');ids.add(k)
        check(valid_range(s,e),f'{k}: invalid interval')
        if valid_range(s,e):
            check(s>=prev,f'{k}: overlapping narration');prev=e
            check(sc in scenes and scenes[sc][0]<=s<e<=scenes[sc][1],f'{k}: outside assigned scene')
        tx=x.get('text');check(isinstance(tx,str) and bool(tx.strip()),f'{k}: empty narration');voice.append(tx or '')
    prev=0;captions=[]
    for i,x in enumerate(t.get('captions',[]),1):
        s=x.get('start_frame');e=x.get('end_frame');tx=x.get('text')
        check(valid_range(s,e),f'Caption {i}: invalid interval')
        if valid_range(s,e):check(s>=prev,f'Caption {i}: overlap');prev=e
        check(isinstance(tx,str) and bool(tx.strip()),f'Caption {i}: empty');captions.append(tx or '')
    if voice and captions and not t.get('caption_parity_exception'):
        normalize=lambda strings:' '.join(' '.join(strings).split())
        check(normalize(voice)==normalize(captions),'Narration and captions differ; document intentional exception if justified')
    print(json.dumps({'status':'fail' if issues else 'pass','version':t.get('version'),'duration_seconds':n/fps,'frames':n,'scenes':len(scenes),'narration_segments':len(voice),'caption_cues':len(captions),'issues':issues,'limits':'Structure only; not evidence, asset existence, visual readability, speech or creative QA.'},ensure_ascii=False,indent=2))
    return int(bool(issues))
if __name__=='__main__':
    try: sys.exit(main())
    except (ValueError,KeyError,TypeError,OSError) as e:
        print(json.dumps({'status':'fail','issues':[str(e)]}));sys.exit(1)
