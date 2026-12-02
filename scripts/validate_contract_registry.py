"""Check catalogue shape and C0-hosted reference bytes, not owner adoption."""
import hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def validate(root=ROOT):
    root=Path(root); inv=root/'docs/inventory'; d=json.loads((inv/'contract-registry.v1.json').read_bytes()); repos={x['github_repo'] for x in json.loads((inv/'repositories.json').read_bytes())}; c0=next(x for x in repos if x.split('/')[-1].lower()=='koa-digital-ecosystem')
    def need(ok):
        if not ok:raise ValueError('INVALID_C0_CONTRACT_CATALOG')
    def file(f):
        need(f['repo'] in repos and re.fullmatch('[a-f0-9]{64}',f['sha256']) and re.fullmatch('[A-Za-z0-9][A-Za-z0-9_.\\/-]{0,249}',f['path']) and all(s not in ('.','..','') for s in f['path'].split('/')))
        if f['repo']==c0:
            p=root/f['path'];need(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(root.resolve()) and hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256'])
    need(d['format']=='koa.contract-registry.v1' and d['qualification']=='NOT_EVALUATED' and d['coverage']=='PARTIAL' and d['classification']=='OBSERVED_SNAPSHOT_CANDIDATE')
    ids=set();physical=set()
    for c in d['contracts']:
        need(c['id'] not in ids and c['owner'] in repos);ids.add(c['id']);own={}
        for f in c['files']:
            file(f);key=(f['repo'],f['path'].casefold());need(f['repo']==c['owner'] and key not in physical);physical.add(key);own[f['path']]=f['sha256']
        for f in c['copies']:
            file(f);key=(f['repo'],f['path'].casefold());need(key not in physical and own.get(f['of_path'])==f['sha256']);physical.add(key)
    for f in d['owner_catalogs']+d['references']:file(f)
    return len(ids)
if __name__=='__main__': print('C0 catalogue references:',validate(),'(partial; not qualified)')
