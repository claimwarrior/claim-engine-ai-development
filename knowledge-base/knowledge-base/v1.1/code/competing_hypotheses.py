# -*- coding: utf-8 -*-
"""Phase 3.3 - competing-hypothesis evaluation per damage mechanism. For each candidate cause, give
supporting evidence, contradictory evidence, missing evidence, verification methods, and an uncertainty
level. Domain/technical knowledge (labeled general guidance - requires expert review). The policyholder-
favorable explanation is NOT auto-selected; the engine lists all and marks what evidence would decide."""
H={
 'roof_wind_hail':[
  ('Recent hail/wind impact (covered peril)',['date-matched NOAA hail/gust event','fresh mat fracture / spatter on soft metals','directional/zone pattern (ASCE 7)'],['no qualifying event near DOL','only oxidized/old marks','field-wide uniform (not zone) pattern'],['NOAA/METAR for the DOL','HAAG functional test squares','pre-loss aerial imagery'],['HAAG functional-damage test','ASTM D3161/D7158 rating vs gusts'],'medium'),
  ('Age-related deterioration / wear (often excluded)',['roof at/near end of service life','oxidation, granule loss consistent with age','no qualifying event'],['fresh fractures','qualifying event present'],['roof age / install date','maintenance history'],['core sampling / weathering assessment'],'medium'),
  ('Installation defect (may be excluded as workmanship)',['field-wide fastener/sealant defects','uniform non-creased lift','no qualifying event'],['damage concentrated in ASCE 7 zones','creasing present'],['lift-shingle fastener inspection','manufacturer install spec'],['fastener count/placement inspection'],'medium'),
  ('Manufacturing defect',['same-lot failure pattern','manufacturer advisory/recall'],['damage tracks weather, not lot'],['shingle lot/manufacturer records'],['lab analysis of samples'],'high'),
  ('Mechanical / foot-traffic damage',['localized, traffic-path marks'],['widespread, weather-pattern damage'],['inspection notes on traffic paths'],['on-roof inspection'],'high'),
  ('Prior unrepaired damage (pre-existing)',['prior claim / pre-loss imagery shows damage'],['no prior record; damage fresh'],['prior-claim history','date-stamped pre-loss imagery'],['weathering comparison'],'medium')],
 'water_plumbing':[
  ('Sudden & accidental discharge (covered)',['single event, clean break/burst','rapid saturation pattern'],['staining rings / long-term seepage marks','corrosion over time'],['plumber report','moisture mapping'],['moisture-meter mapping; Cat 1/2/3 (IICRC S500)'],'medium'),
  ('Long-term seepage / repeated leakage (often excluded)',['tide lines / staining layers','corrosion, microbial growth'],['sudden-event evidence'],['date-of-onset','maintenance records'],['destructive moisture inspection'],'medium'),
  ('Wear/corrosion of plumbing (age)',['corroded supply lines, old fittings'],['new fittings, sudden rupture'],['pipe age/material'],['pipe-material metallurgy'],'medium'),
  ('Installation/workmanship defect',['improper joints/solder, code non-compliance'],['code-compliant install'],['permit/inspection records'],['joint/fitting inspection'],'medium'),
  ('Sewer/drain backup (endorsement-dependent)',['backup from sewer/drain line'],['supply-side failure'],['sewer scope','endorsement check (e.g. HQ-208)'],['sewer camera scope'],'medium'),
  ('Flood (separate flood policy)',['surface water / rising water intrusion'],['internal plumbing source'],['flood vs water-damage classification'],['elevation/inundation analysis'],'high')],
 'fire_smoke':[
  ('Fire/smoke from the covered event',['continuity of soot/char from origin','HVAC-distributed residue'],['pre-existing soot','industrial/agricultural source'],['NFPA 921 origin & cause','chloride/soot testing'],['NFPA 921; corrosive-byproduct testing'],'medium'),
  ('Pre-existing contamination / soot',['historical cooking/smoking residue'],['event-continuous distribution'],['pre-loss condition'],['comparative sampling'],'medium'),
  ('Cosmetic residue vs functional damage',['surface residue, cleanable'],['embedded corrosive byproducts, odor'],['cleaning test','odor assessment'],['cleaning vs replacement test'],'medium'),
  ('Electrical/appliance ignition (coverage/subrogation)',['origin at electrical/appliance'],['external ignition source'],['origin-cause report'],['NFPA 921 electrical analysis'],'high')],
 'structural_foundation':[
  ('Sudden covered movement (e.g., plumbing-leak-induced)',['recent leak + correlated movement'],['long-term differential settlement'],['plumbing test','elevation survey'],['relative-elevation survey; geotech'],'medium'),
  ('Pre-existing / long-term settlement (often excluded)',['historic cracking, prior movement'],['recent event correlation'],['pre-loss elevation survey','prior records'],['geotechnical soil analysis'],'medium'),
  ('Expansive/consolidating soil (earth-movement exclusion)',['soil type, seasonal movement'],['covered-peril trigger'],['soils report'],['geotechnical investigation'],'high'),
  ('Original construction/design defect',['under-designed footing/compaction'],['adequate original design'],['construction/permit records'],['structural engineering review'],'high'),
  ('Drainage/grading / maintenance',['poor drainage, grading toward structure'],['adequate drainage'],['site drainage assessment'],['grading/drainage inspection'],'medium')],
 'commercial_bi':[
  ('Covered business-interruption loss',['direct physical loss triggering suspension','period-of-restoration documentation'],['no covered physical loss','suspension unrelated'],['financials, restoration timeline'],['income-loss calculation; period-of-restoration analysis'],'medium'),
  ('Loss outside the period of restoration / ordinary payroll limits',['claimed period exceeds restoration'],['within restoration period'],['restoration schedule'],['forensic accounting'],'medium')]}
def hypotheses(mechanism):
    items=H.get(mechanism, [])
    out=[]
    for name,sup,con,miss,ver,unc in items:
        out.append({'explanation':name,'supporting_evidence':sup,'contradictory_evidence':con,'missing_evidence':miss,'verification_methods':ver,'uncertainty':unc,'knowledge_category':'general_technical_guidance (requires expert review; not proven by a historical case)'})
    return out
if __name__=='__main__':
    import json,sys
    print(json.dumps(hypotheses(sys.argv[1] if len(sys.argv)>1 else 'roof_wind_hail'),indent=1))
