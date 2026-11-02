# -*- coding: utf-8 -*-
"""Phase 8 - append-only version store. Records are never overwritten; each change appends a new version
with a state. States: SOURCE_EXTRACTED | AI_DERIVED | PENDING_REVIEW | EXPERT_APPROVED | REJECTED | SUPERSEDED."""
import os, json, time
STATES={'SOURCE_EXTRACTED','AI_DERIVED','PENDING_REVIEW','EXPERT_APPROVED','REJECTED','SUPERSEDED'}
def _store(d): return os.path.join(d,'knowledge_versions.jsonl')
def append_version(data_dir, record_id, state, payload, actor='system', note=''):
    assert state in STATES, 'bad state'
    v={'record_id':record_id,'state':state,'version_ts':time.strftime('%Y-%m-%dT%H:%M:%S'),'actor':actor,'note':note,'payload':payload}
    with open(_store(data_dir),'a',encoding='utf-8') as f: f.write(json.dumps(v,ensure_ascii=False)+'\n')
    return v
def history(data_dir, record_id):
    if not os.path.exists(_store(data_dir)): return []
    with open(_store(data_dir),encoding='utf-8') as f:
        return [r for l in f if l.strip() for r in [json.loads(l)] if r['record_id']==record_id]
def current_state(data_dir, record_id):
    h=history(data_dir,record_id); return h[-1]['state'] if h else None
