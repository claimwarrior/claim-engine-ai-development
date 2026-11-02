# -*- coding: utf-8 -*-
"""Phase 8 - detect gap -> find existing knowledge -> ingest new evidence -> extract CANDIDATE intelligence
-> link to source documents -> mark PENDING_REVIEW. No automatic promotion. A candidate requires a source
citation to be created."""
import os, sys, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hybrid_retrieval as HR, knowledge_versioning as KV
def detect_gap(query, mechanism=None, min_results=2):
    res=HR.search(query, mechanism=mechanism, top=5)
    return {'query':query,'is_gap':len(res)<min_results or not any(r['carrier_position_documented'] for r in res),
            'existing':res,'suggested_research':['acquire an engineer report or denial letter establishing the carrier position for this mechanism','obtain an independent estimate for scope comparison']}
def ingest_candidate(data_dir, candidate, source_documents, derivation='AI_DERIVED', actor='copilot'):
    if not source_documents: raise ValueError('a candidate requires at least one source document citation')
    rid='CE-CAND-'+hashlib.sha256(json.dumps(candidate,sort_keys=True).encode()).hexdigest()[:24]
    payload={'candidate':candidate,'source_documents':source_documents,'derivation':derivation}
    KV.append_version(data_dir, rid, derivation, payload, actor=actor, note='candidate extracted')
    KV.append_version(data_dir, rid, 'PENDING_REVIEW', payload, actor=actor, note='routed for review')
    return rid
