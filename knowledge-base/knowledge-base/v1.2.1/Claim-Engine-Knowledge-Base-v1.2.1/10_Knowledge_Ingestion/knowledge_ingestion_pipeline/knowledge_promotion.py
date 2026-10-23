# -*- coding: utf-8 -*-
"""Phase 8 - promote/reject/supersede. Promotion to EXPERT_APPROVED REQUIRES a named human approver; only
then is the record added to the active retrieval index. Rejections and supersessions are recorded, not
deleted. No automatic promotion of AI-generated conclusions."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import knowledge_versioning as KV
from retrieval_data import validate_candidate
def promote(data_dir, record_id, approver):
    if not approver: raise ValueError('promotion requires a named human approver (expert review)')
    if KV.current_state(data_dir, record_id)!='PENDING_REVIEW': raise ValueError('record is not PENDING_REVIEW')
    h=KV.history(data_dir, record_id); payload=h[-1]['payload']
    validate_candidate(payload)
    KV.append_version(data_dir, record_id, 'EXPERT_APPROVED', payload, actor=approver, note='approved -> added to active index')
    with open(os.path.join(data_dir,'approved_knowledge.jsonl'),'a',encoding='utf-8') as f:
        f.write(json.dumps({'record_id':record_id,'approver':approver,'payload':payload},ensure_ascii=False)+'\n')
    return True
def reject(data_dir, record_id, reviewer, reason):
    KV.append_version(data_dir, record_id, 'REJECTED', {'reason':reason}, actor=reviewer, note=reason); return True
def supersede(data_dir, record_id, by_record_id, actor):
    KV.append_version(data_dir, record_id, 'SUPERSEDED', {'superseded_by':by_record_id}, actor=actor, note='superseded'); return True
