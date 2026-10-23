# -*- coding: utf-8 -*-
"""Phase 3 - identify the disputed ISSUES in an ACTIVE claim (not a historical case). An issue is formed
only where the active claim actually states a dispute (a carrier position and/or a damage observation on a
mechanism). Returns issues with mechanism, component, the carrier's active position, and whether that
position is documented in the active file."""
import re
MECH=[('roof_wind_hail',r'\broof\b|shingle|\bhail\b|\bwind\b|storm|uplift|membrane|tpo'),
 ('fire_smoke',r'\bfire\b|smoke|soot|char|burn|flame'),
 ('water_plumbing',r'water|plumb|pipe|leak|moistur|sewer|drain|freez|discharge|seepage|supply line'),
 ('structural_foundation',r'foundation|settl|structural|movement|\bcrack|soil|footing|slab|heave'),
 ('commercial_bi',r'business income|business interruption|loss of income|period of restoration|extra expense')]
COMPONENT=[('roof covering',r'roof|shingle|membrane|tpo|tile'),('plumbing/supply',r'pipe|plumb|supply line|valve|fitting'),
 ('drywall/interior',r'drywall|ceiling|interior|paint'),('foundation/slab',r'foundation|slab|footing'),
 ('framing',r'framing|joist|beam|truss'),('HVAC',r'hvac|duct|smoke contamination'),('wall/siding',r'wall|siding|stucco')]
ADVERSE=re.compile(r'wear and tear|deterioration|long-term|seepage|pre-?existing|settlement|cosmetic|no (functional|covered) damage|maintenance|not (caused|covered)|excluded',re.I)
def _mechs(text):
    out=[]
    for m,p in MECH:
        if m in text or re.search(p,text,re.I): out.append(m)
    return out or ['other_losses']
def _component(text):
    for c,p in COMPONENT:
        if re.search(p,text,re.I): return c
    return 'unspecified'
def _documented(claim, mechanism, statement):
    from evidence_gate import cited
    source=claim.get('carrier_source')
    return bool(statement and cited(source) and source.get('statement')==statement
                and source.get('mechanism')==mechanism and source.get('source_category')=='ACTIVE')

def identify_issues(claim):
    """claim: dict with loss_type, carrier_position, damage_observations, inspection_findings, estimate_disagreements..."""
    blob=' '.join(str(claim.get(k,'')) for k in ('loss_type','carrier_position','damage_observations','inspection_findings','engineering_findings','estimate_disagreements'))
    cpos=str(claim.get('carrier_position','')).strip()
    issues=[]
    mechs=_mechs(blob)
    # primary dispute mechanism(s)
    for m in dict(MECH):
        if m in mechs:
            comp=_component(cpos or blob)
            issues.append({'issue':'%s dispute'%m.replace('_',' '),'damage_mechanism':m,'disputed_building_component':comp,
              'carrier_active_position':cpos or 'NOT PROVIDED',
              'carrier_position_documented':_documented(claim,m,cpos),
              'carrier_position_is_adverse':bool(cpos and ADVERSE.search(cpos)),
              'policyholder_claim':'covered %s loss'%m.replace('_',' ')})
    # estimate/scope dispute as its own issue
    if claim.get('estimate_disagreements'):
        issues.append({'issue':'scope/valuation dispute','damage_mechanism':claim.get('loss_type') or (mechs[0] if mechs else 'other_losses'),
          'disputed_building_component':'per scope line-items','carrier_active_position':str(claim.get('estimate_disagreements')),
          'carrier_position_documented':False,'carrier_position_is_adverse':False,'policyholder_claim':'scope/RCV inadequate'})
    return issues
