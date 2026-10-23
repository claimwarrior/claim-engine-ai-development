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
    c=payload.get('candidate') or {}
    required={'issue_id','parent_case','parent_case_id','damage_mechanism',
              'disputed_building_component','issue_kind','source_document','carrier_position'}
    if not required.issubset(c) or not payload.get('source_documents'):
        raise ValueError('promotion requires a source-linked issue-schema candidate')
    if not isinstance(c['carrier_position'],dict):
        raise ValueError('carrier_position must be structured')
