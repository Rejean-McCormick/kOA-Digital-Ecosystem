"""Check catalogue shape and C0-hosted reference bytes, not owner adoption."""
import hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def validate(root=ROOT):
    root=Path(root); inv=root/'docs/inventory'; d=json.loads((inv/'contract-registry.v1.json').read_bytes()); repos={x['github_repo'] for x in json.loads((inv/'repositories.json').read_bytes())}; c0=next(x for x in repos if x.split('/')[-1].lower()=='koa-digital-ecosystem')
    def need(ok):
        if not ok:raise ValueError('INVALID_C0_CONTRACT_CATALOG')
    mismatches = []
    def file(f):
        need(f['repo'] in repos and re.fullmatch('[a-f0-9]{64}',f['sha256']) and re.fullmatch('[A-Za-z0-9][A-Za-z0-9_.\\/-]{0,249}',f['path']) and all(s not in ('.','..','') for s in f['path'].split('/')))
        if f['repo']==c0:
            p = root / f['path']
            if not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(root.resolve()):
                mismatches.append(f"{f['path']} | missing or invalid path")
            else:
                actual = hashlib.sha256(p.read_bytes()).hexdigest()
                if actual != f['sha256']:
                    mismatches.append(f"{f['path']} | expected {f['sha256']} | actual {actual}")
    need(d['format']=='koa.contract-registry.v1' and d['qualification']=='NOT_EVALUATED' and d['coverage']=='PARTIAL' and d['classification']=='OBSERVED_SNAPSHOT_CANDIDATE')
    ids=set();physical=set()
    for c in d['contracts']:
        need(c['id'] not in ids and c['owner'] in repos);ids.add(c['id']);own={}
        for f in c['files']:
            file(f);key=(f['repo'],f['path'].casefold());need(f['repo']==c['owner'] and key not in physical);physical.add(key);own[f['path']]=f['sha256']
        for f in c['copies']:
            file(f);key=(f['repo'],f['path'].casefold());need(key not in physical and own.get(f['of_path'])==f['sha256']);physical.add(key)
    for f in d['owner_catalogs']+d['references']:file(f)
    if mismatches:
        raise ValueError('INVALID_C0_CONTRACT_CATALOG\n' + '\n'.join(sorted(set(mismatches))))
    return len(ids)
def validate_additional(root=ROOT):
    """Validate additional offline observations without changing legacy pins."""
    root=Path(root)
    inv=root/'docs/inventory'
    registry=json.loads((inv/'contract-registry.v1.json').read_bytes())
    additional=json.loads((inv/'additional-repositories.v1.json').read_bytes())
    canonical={r['github_repo'].casefold() for r in json.loads((inv/'repositories.json').read_bytes())}
    ledger_path='docs/inventory/owner-source-observations-2026-12-16.v1.json'
    ledger=json.loads((root/ledger_path).read_bytes())
    def need(ok, message):
        if not ok: raise ValueError(message)
    def digest(value):
        return isinstance(value,str) and re.fullmatch('[a-f0-9]{64}',value) is not None
    def safe_path(value):
        return isinstance(value,str) and re.fullmatch('[A-Za-z0-9][A-Za-z0-9_./-]{0,249}',value) is not None and all(x not in ('','.','..') for x in value.split('/'))
    need(ledger['classification']=='OBSERVED_SNAPSHOT' and ledger['canonical_baseline_count']==55 and len(canonical)==55,'invalid observation scope')
    identities={}
    for r in additional['repositories']+additional.get('local_snapshot_repositories',[]):
        owner=r.get('github_repo') or r['id']
        need(owner.casefold() not in canonical and owner.casefold() not in {k.casefold() for k in identities},'duplicate additional identity')
        if owner.startswith('LocalSnapshot/'):
            need(r.get('github_repo') is None and r.get('github_url') is None and r.get('scope')=='UNKNOWN','invented remote identity')
        identities[owner]=r
    owners={}
    for obs in ledger['observations']:
        owner=obs['owner_id']
        need(owner in identities and owner not in owners,'unknown/duplicate observation owner')
        identity=identities[owner]
        need(identity['local_root']==obs['declared_source_root'] and identity['observed_version']==obs['observed_version'],'identity/version drift')
        need(identity['latest_snapshot_observation']=={'status':'OBSERVED_SNAPSHOT','date':ledger['as_of'],'ledger':ledger_path},'missing observation provenance')
        need(obs['status']=='OBSERVED_SNAPSHOT' and obs['qualification']=='NOT_EVALUATED' and obs['git_origin']==obs['git_head']=='UNKNOWN' and digest(obs['archive_sha256']),'invalid offline provenance')
        files={}
        for f in obs['source_files']:
            need(safe_path(f['path']) and f['path'] not in files and digest(f['sha256']),'invalid source file reference')
            files[f['path']]=f['sha256']
        need(obs['version_source'] in files,'version source not fingerprinted')
        owners[owner]=files
    need(set(owners)=={'Rejean-McCormick/Kor','Rejean-McCormick/KorDiag','Rejean-McCormick/Khorus','Rejean-McCormick/Inkuisite'},'additional observation coverage mismatch')
    ids={c['id'] for c in registry['contracts']}
    covered=set()
    states={'OWNER_SCHEMA_OBSERVED','LOCAL_API_OBSERVED','PINNED_CONSUMER_COPY_OBSERVED','LOCAL_FORMAT_OBSERVED','DESIGN_REFERENCE_OBSERVED'}
    count=0
    for item in registry['additional_owner_candidates']:
        owner=item['observed_repository']
        need(item['id'] not in ids and owner in owners and item['source_observation']==ledger_path,'invalid or duplicate candidate')
        ids.add(item['id'])
        covered.add(owner)
        need(item['state'] in states and item['qualification']=='NOT_EVALUATED' and (item['version'] is None or isinstance(item['version'],str) and item['version']) and item['note'] and item['files'],'unsafe candidate classification')
        for f in item['files']:
            need(owners[owner].get(f['path'])==f['sha256'],'candidate fingerprint not in observed owner archive')
        count+=1
    need(covered==set(owners),'missing candidate owner')
    return count


if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--additional-only',action='store_true')
    args=parser.parse_args()
    if not args.additional_only:
        print('C0 catalogue references:',validate(),'(partial; not qualified)')
    if args.additional_only or 'additional_owner_candidates' in json.loads((ROOT/'docs/inventory/contract-registry.v1.json').read_bytes()):
        print('Additional offline candidates:',validate_additional(),'(not qualified)')

