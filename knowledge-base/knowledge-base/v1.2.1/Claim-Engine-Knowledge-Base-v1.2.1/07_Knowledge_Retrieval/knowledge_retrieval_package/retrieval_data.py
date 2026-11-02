"""Data resolver for source layout and the packaged v1.2.1 layout; no archival copies."""
import json
from pathlib import Path


def data_path(here, filename):
    here=Path(here).resolve()
    normal=here.parent/'data'/filename
    if normal.exists(): return normal
    folders={'claim_issues.jsonl':'02_Issue_Level_Intelligence',
             'CLAIM_INTELLIGENCE_RECORDS.jsonl':'01_Historical_Case_Intelligence',
             'claim_strategy_playbooks.jsonl':'05_Strategy_Playbooks',
             'CLAIM_STRATEGY_PLAYBOOKS.jsonl':'05_Strategy_Playbooks'}
    for root in here.parents:
        if root.name=='Claim-Engine-Knowledge-Base-v1.2.1':
            path=root/folders.get(filename,'')/filename
            if path.exists(): return path
    raise FileNotFoundError('retrieval data missing: '+filename)


def approved_issues(data_dir):
    """Latest version log is authoritative, including rejection/supersession.

    Only complete issue-schema candidates are indexed. Bad/unknown candidate schemas are
    rejected on promotion. Reload at each search so a running process sees promotions.
    """
    path=Path(data_dir)/'knowledge_versions.jsonl'
    if not path.exists(): return []
    latest={}
    for line in path.read_text().splitlines():
        if line.strip():
            r=json.loads(line); latest[r['record_id']]=r
    out=[]
    for rid,r in latest.items():
        if r['state']=='EXPERT_APPROVED':
            try:
                validate_candidate(r['payload'])
            except ValueError:
                continue  # Legacy incompatible candidates are disclosed by retrieval_methods().
            c=dict(r['payload']['candidate']); c['promotion_record_id']=rid
            c['expert_approver']=r['actor']; out.append(c)
    return out


def validate_candidate(payload):
    if not isinstance(payload, dict) or not isinstance(payload.get('candidate'), dict):
        raise ValueError('promotion requires a structured candidate')
    c=payload.get('candidate') or {}
    required={'issue_id','parent_case','parent_case_id','damage_mechanism',
              'disputed_building_component','issue_kind','source_document','carrier_position'}
    if not required.issubset(c) or not payload.get('source_documents'):
        raise ValueError('promotion requires a source-linked issue-schema candidate')
    if not isinstance(c['carrier_position'],dict):
        raise ValueError('carrier_position must be structured')
    for key in required - {'source_document','carrier_position'}:
        if not isinstance(c[key],str) or not c[key].strip():
            raise ValueError('promotion requires nonempty '+key)
    def citation(value):
        if not isinstance(value,dict): return None
        identity=value.get('document_id') or value.get('file')
        page=value.get('page')
        if not isinstance(identity,str) or not identity.strip() or type(page) is not int or page < 1:
            return None
        return identity,page
    source=citation(c['source_document'])
    refs=payload['source_documents']
    if not source or not isinstance(refs,list) or not refs or any(citation(v) is None for v in refs):
        raise ValueError('promotion requires valid source document/page citations')
    if source not in [citation(v) for v in refs]:
        raise ValueError('candidate source must match its supplied citations')
    cp=c['carrier_position']
    if type(cp.get('documented')) is not bool:
        raise ValueError('carrier documented must be boolean')
    if cp['documented']:
        if not isinstance(cp.get('statement'),str) or not cp['statement'].strip():
            raise ValueError('documented carrier position requires a statement')
        carrier_ref=citation({'file':cp.get('source_file'),'page':cp.get('source_page')})
        if not carrier_ref or carrier_ref not in [citation(v) for v in refs]:
            raise ValueError('carrier position requires a matching document/page citation')
