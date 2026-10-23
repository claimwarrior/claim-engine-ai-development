# -*- coding: utf-8 -*-
"""Phase 4.2 - evidence-quality ranking. A directly relevant engineering finding outranks an unrelated
lawsuit that merely shares insurance keywords. Combines 8 factors into a score."""
def rank_score(text_sim, record, query_mech=None, query_component=None, query_state=None):
    r=record
    s = 1.00*text_sim                                   # 1 relevance to the issue
    if query_mech and r.get('damage_mechanism')==query_mech: s+=0.25   # 2 damage-mechanism match
    if query_component and r.get('disputed_building_component')==query_component: s+=0.12  # 3 component match
    cp=r.get('carrier_position') or {}
    if cp.get('documented'): s+=0.30                    # 4/6 verified technical finding / actual carrier position present
    if r.get('verification_status')=='SOURCE_EXTRACTED': s+=0.10       # 5 source-document quality
    if (r.get('outcome') or {}).get('source','').startswith('documented'): s+=0.10  # evidence completeness (outcome)
    if query_state and (r.get('jurisdiction') or {}).get('state')==query_state: s+=0.08  # 8 jurisdictional relevance
    return s
