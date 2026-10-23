# -*- coding: utf-8 -*-
"""Phase 5 - expand the strategy playbooks across the major property-damage categories. Each playbook has
the 10 required fields. Playbooks authored from general domain knowledge are labeled
'general_domain_knowledge (requires expert review)'; they are NOT presented as proven by a historical case.
Where historical issues share the playbook's mechanism + a denial-ground signal, their case IDs are attached
as 'historical_source_references'. Outputs claim_strategy_playbooks.jsonl + playbook_issue_mapping.jsonl."""
import os, sys, json, collections
D=sys.argv[1]
def P(pid, cat, mech, title, cond, evid, compet, invest, cover, limits, carrier_ok, challenge_ok, gaps):
    return {'playbook_id':pid,'loss_category':cat,'applicable_mechanisms':[mech],'title':title,
      'applicable_claim_conditions':cond,'relevant_evidence':evid,'competing_explanations':compet,
      'investigation_methods':invest,'potential_coverage_questions':cover,'technical_limitations':limits,
      'when_carrier_position_may_be_supported':carrier_ok,'when_challenge_may_be_supportable':challenge_ok,
      'evidence_gaps':gaps,'knowledge_category':'general_domain_knowledge (requires expert review; NOT proven by a historical case)',
      'historical_source_references':[], 'review_status':'PENDING_EXPERT_REVIEW','schema_version':'1.1'}
PB=[
 # ROOF / WIND / HAIL
 P('PB-ROOF-HAIL-VS-DETERIORATION','roof_wind_hail','roof_wind_hail','Hail vs deterioration',
   ['carrier attributes roof damage to age/wear not hail'],['NOAA hail report','mat-fracture test squares','soft-metal spatter','pre-loss aerial imagery'],
   ['recent hail','age/wear','installation defect','prior damage'],['HAAG functional test squares per slope','freshness vs oxidation','ASCE 7 zone pattern'],
   ['is there a cosmetic-damage exclusion endorsement?'],['hail-size thresholds are probabilistic; cosmetic-vs-functional is contestable'],
   ['roof genuinely at end of life, oxidized substrate, no qualifying event'],['functional test squares + a date-matched qualifying event contradict the age theory'],['NOAA event verification','test-square documentation']),
 P('PB-ROOF-WIND-UPLIFT-VS-INSTALL','roof_wind_hail','roof_wind_hail','Wind uplift vs installation defect',
   ['carrier calls lifted shingles an installation/workmanship defect'],['creasing/sealant-separation photos','ASCE 7 zone mapping','fastener inspection'],
   ['covered wind uplift','installation defect','age'],['lift-shingle fastener count/placement','field-wide vs zone pattern','manufacturer install spec'],
   ['is workmanship excluded, and does an ensuing-loss exception apply?'],['defect vs wind can coexist; allocation is judgment'],
   ['field-wide un-creased lift + documented fastening defects + no qualifying event'],['creasing + ASCE 7 perimeter/corner concentration + a qualifying event'],['fastener inspection','gust data']),
 P('PB-ROOF-FUNCTIONAL-VS-COSMETIC','roof_wind_hail','roof_wind_hail','Functional vs cosmetic damage',
   ['carrier concedes marks but calls them cosmetic'],['mat-fracture (tactile)','collateral spatter','test-square density'],
   ['functional hail','cosmetic only'],['HAAG test squares','soft-metal collateral survey'],['cosmetic-damage exclusion endorsement present?'],
   ['on shingles, "cosmetic" is itself contestable'],['genuinely no mat fracture, only soft-metal indentations, sub-threshold hail'],['documented mat fracture + collateral spatter'],['functional-damage test data']),
 P('PB-ROOF-REPAIRABILITY','roof_wind_hail','roof_wind_hail','Repairability disputes',
   ['carrier offers spot repair vs replacement'],['test-square density across slopes','brittleness/seal-failure test'],
   ['repairable localized damage','slope/whole-roof replacement warranted'],['repairability test','slope-by-slope density'],
   ['does the policy require matching?'],['repairability is a judgment call; depends on density + brittleness'],['damage genuinely localized and repairable'],['widespread density or failed repairability test'],['slope-level density data']),
 P('PB-ROOF-MATCHING','roof_wind_hail','roof_wind_hail','Matching / material availability',
   ['replacement material no longer available to match'],['discontinued-product documentation','line-of-sight matching'],
   ['matching required by policy/statute','repair acceptable'],['product-availability research','state matching-law check'],
   ['does state law / policy require matching of adjacent undamaged areas?'],['matching rules are state-specific'],['no matching obligation in the policy/state'],['documented unavailability + a state matching requirement (VERIFY)'],['state matching-law research']),
 P('PB-ROOF-FULL-VS-LOCALIZED','roof_wind_hail','roof_wind_hail','Full replacement vs localized repair',
   ['scope dispute: slope vs whole roof'],['per-slope test squares','tie-in/seal-integrity assessment'],
   ['localized repair','full replacement'],['test squares all slopes','seal-integrity on adjacent'],['matching + building-code triggers?'],['judgment-intensive'],['limited, isolated damage'],['widespread multi-slope functional damage'],['complete slope data']),
 # WATER / PLUMBING
 P('PB-WATER-SUDDEN-VS-SEEPAGE','water_plumbing','water_plumbing','Sudden discharge vs long-term seepage',
   ['carrier denies citing long-term seepage/repeated leakage'],['date-of-onset','clean break vs tide-lines/corrosion','moisture mapping'],
   ['sudden & accidental (covered)','gradual seepage (often excluded)'],['moisture-meter mapping','IICRC S500 class','plumber failure analysis'],
   ['seepage/repeated-leakage exclusion; ensuing-loss exception?'],['onset timing is often inferential'],['tide lines, corrosion, microbial growth indicate long-term'],['single clean break/burst with rapid saturation and no prior staining'],['date-of-onset evidence']),
 P('PB-WATER-HIDDEN-MOISTURE','water_plumbing','water_plumbing','Hidden moisture / concealed damage',
   ['concealed moisture behind walls disputed'],['thermal imaging','moisture meter','cavity inspection'],
   ['covered hidden damage','pre-existing moisture'],['IR thermography','invasive moisture mapping'],['hidden-decay vs collapse provisions?'],['non-invasive readings can miss cavities'],['pre-existing moisture documented'],['IR + meter confirm active concealed moisture tied to the event'],['destructive inspection access']),
 P('PB-WATER-MOLD-MICROBIAL','water_plumbing','water_plumbing','Mold / microbial exclusions',
   ['mold limitation/exclusion invoked'],['lab sampling','moisture source + duration'],
   ['ensuing mold from covered water','excluded pre-existing mold'],['air/surface sampling','S520 assessment'],['mold sublimit/exclusion; ensuing-loss?'],['mold causation + timing contested'],['long-standing mold unrelated to the event'],['mold ensues from a covered sudden water event within the sublimit'],['source+duration proof']),
 P('PB-WATER-DRYING-MITIGATION','water_plumbing','water_plumbing','Drying and mitigation scope',
   ['mitigation/drying invoice disputed'],['IICRC S500 drying logs','moisture readings','equipment logs'],
   ['reasonable mitigation','over-scoped mitigation'],['drying-log review','psychrometric analysis'],['mitigation reasonableness/limits?'],['reasonableness is judgment'],['equipment/time exceeds standard'],['S500-compliant logs justify the scope'],['complete drying documentation']),
 P('PB-WATER-MIGRATION-CONCEALED','water_plumbing','water_plumbing','Water migration / concealed damage',
   ['extent of migration disputed'],['moisture mapping path','material saturation'],['migrated covered damage','separate cause'],['full-path moisture mapping'],['resulting-damage scope?'],['migration path inference'],['damage outside the migration path'],['continuous moisture path from the covered source'],['mapping across assemblies']),
 P('PB-WATER-REPAIR-VS-REPLACE','water_plumbing','water_plumbing','Repair vs replacement (water)',
   ['dry-out/repair vs replace dispute'],['material saturation level','delamination/warping'],['repairable','replacement warranted'],['moisture + material-integrity testing'],['RCV repair/replace condition?'],['material-dependent'],['materials dried within tolerance'],['irreversible saturation/warping'],['material-integrity data']),
 # FIRE / SMOKE
 P('PB-FIRE-VISIBLE-VS-CONCEALED','fire_smoke','fire_smoke','Visible vs concealed fire damage',
   ['carrier pays visible, disputes concealed'],['char-continuity mapping','cavity inspection'],['concealed fire/heat damage','no concealed damage'],['thermal + cavity inspection','char mapping'],['resulting/ensuing damage scope?'],['concealed extent hard to bound'],['no evidence beyond the visible area'],['char/heat continuity into concealed assemblies'],['invasive inspection']),
 P('PB-FIRE-SMOKE-MIGRATION','fire_smoke','fire_smoke','Smoke migration',
   ['smoke damage to adjacent rooms disputed'],['soot-continuity mapping','HVAC pathway analysis'],['event smoke migration','pre-existing/other-source soot'],['soot sampling by room','HVAC inspection'],['which rooms are within the covered loss?'],['migration boundaries contested'],['soot is pre-existing or from another source'],['continuous soot/odor tied to the event via HVAC pathways'],['room-by-room sampling']),
 P('PB-FIRE-SOOT-RESIDUE','fire_smoke','fire_smoke','Soot and residue',
   ['soot residue cleanability disputed'],['residue pH/chloride testing','surface vs embedded'],['corrosive functional residue','cleanable cosmetic residue'],['chloride/acidity testing','corrosion assessment'],['cleaning vs replacement coverage?'],['residue chemistry varies'],['surface residue cleanable to pre-loss'],['corrosive byproducts embedded in materials'],['laboratory residue analysis']),
 P('PB-FIRE-HVAC-CONTAMINATION','fire_smoke','fire_smoke','HVAC contamination',
   ['HVAC cleaning/replacement disputed'],['duct soot sampling','coil/component inspection'],['contaminated HVAC','clean HVAC'],['NADCA duct inspection','component swab testing'],['cleaning vs replacement; ensuing?'],['sampling access limits'],['ducts test clean'],['duct/component soot above thresholds'],['duct sampling']),
 P('PB-FIRE-CLEANING-VS-REPLACEMENT','fire_smoke','fire_smoke','Cleaning vs replacement',
   ['restorable-vs-replace dispute'],['restorability testing','odor persistence'],['restorable','replacement warranted'],['test-cleaning','odor assessment'],['restoration reasonableness?'],['restorability judgment'],['test-cleaning restores to pre-loss'],['persistent odor/contamination after cleaning'],['restorability test results']),
 P('PB-FIRE-ODOR','fire_smoke','fire_smoke','Odor remediation',
   ['odor remediation scope disputed'],['odor-source mapping','sealing/encapsulation need'],['event odor','unrelated odor'],['odor assessment','ozone/hydroxyl test'],['odor as covered resulting damage?'],['odor is subjective'],['odor pre-dates or unrelated'],['persistent event-linked odor in porous materials'],['odor-source documentation']),
 P('PB-FIRE-STRUCTURAL','fire_smoke','fire_smoke','Structural fire damage',
   ['heat damage to framing disputed'],['char-depth measurement','member capacity analysis'],['heat-compromised structure','cosmetic char only'],['char-depth gauging','structural engineering review'],['code-upgrade (Ordinance & Law)?'],['char-depth vs capacity judgment'],['surface char without capacity loss'],['char depth reducing member capacity'],['engineering capacity analysis']),
 # STRUCTURAL
 P('PB-STRUCT-SETTLEMENT-VS-SUDDEN','structural_foundation','structural_foundation','Settlement vs sudden movement',
   ['carrier cites pre-existing/long-term settlement'],['crack-age indicators','relative-elevation survey','event correlation'],['sudden covered movement','long-term settlement (often excluded)'],['elevation survey','crack monitoring','plumbing test'],['earth-movement exclusion; plumbing-leak ensuing-loss exception?'],['movement timing hard to date'],['historic cracking, prior movement, no event'],['a covered trigger (e.g. plumbing leak) correlates with new movement'],['pre-loss elevation baseline']),
 P('PB-STRUCT-FOUNDATION-CRACK','structural_foundation','structural_foundation','Foundation cracking',
   ['foundation cracks disputed as cosmetic/pre-existing'],['crack width/pattern','prior imagery'],['covered movement','cosmetic/pre-existing'],['crack mapping','monitoring over time'],['cosmetic vs structural threshold?'],['crack cause is multifactorial'],['stable hairline/cosmetic cracks'],['active, widening structural cracks tied to a covered event'],['monitoring data']),
 P('PB-STRUCT-FRAMING-DEFORMATION','structural_foundation','structural_foundation','Framing deformation',
   ['framing deflection/deformation disputed'],['deflection measurement','load-path analysis'],['event deformation','design/age deformation'],['level/plumb survey','structural review'],['resulting-damage coverage?'],['deformation causation judgment'],['within original design tolerance'],['new deformation beyond tolerance tied to the event'],['engineering measurements']),
 P('PB-STRUCT-DIFFERENTIAL','structural_foundation','structural_foundation','Differential movement',
   ['differential movement across the structure'],['relative-elevation survey','soil consistency'],['covered cause','soil/consolidation'],['elevation survey','geotechnical soils report'],['earth-movement vs covered peril allocation?'],['soil contribution judgment'],['expansive/consolidating soil pattern'],['covered-peril trigger with correlated differential movement'],['geotechnical report']),
 P('PB-STRUCT-SOIL-DRAINAGE','structural_foundation','structural_foundation','Soil and drainage conditions',
   ['carrier cites soil/drainage/maintenance'],['site grading','drainage patterns'],['covered cause','drainage/maintenance (often excluded)'],['site-drainage assessment','geotech'],['maintenance/earth-movement exclusions?'],['site-condition causation'],['poor drainage/grading toward structure'],['a covered peril overrides the site condition as proximate cause'],['site assessment']),
 P('PB-STRUCT-ENGINEERING-CAUSATION','structural_foundation','structural_foundation','Engineering causation disputes',
   ['competing engineer causation opinions'],['both engineers\' methodologies','field data'],['insured expert causation','carrier expert causation'],['independent peer review','methodology audit (Daubert-adjacent)'],['admissibility of expert opinion?'],['methodology quality varies'],['insured expert skipped recommended testing'],['carrier expert methodology is unsupported and insured expert applied proper testing'],['complete test records']),
 # COMMERCIAL
 P('PB-COMM-BI-DOCUMENTATION','commercial_bi','commercial_bi','Business interruption documentation',
   ['BI loss amount disputed'],['financials','sales records','restoration timeline'],['covered BI loss','overstated/unrelated loss'],['forensic accounting','income-loss model'],['BI trigger: direct physical loss causing suspension?'],['projection assumptions'],['no covered physical loss or suspension unrelated'],['documented physical loss causing a measurable suspension'],['complete financials']),
 P('PB-COMM-PERIOD-RESTORATION','commercial_bi','commercial_bi','Period of restoration',
   ['claimed restoration period disputed'],['repair schedule','contractor timeline'],['reasonable restoration period','inflated period'],['restoration-schedule analysis'],['period-of-restoration definition/limits?'],['schedule estimation'],['claimed period exceeds reasonable restoration'],['documented restoration timeline supports the period'],['repair schedule proof']),
 P('PB-COMM-EXTRA-EXPENSE','commercial_bi','commercial_bi','Extra expense',
   ['extra-expense items disputed'],['invoices','necessity justification'],['necessary extra expense','non-covered expense'],['expense-necessity review'],['extra-expense coverage limits?'],['necessity judgment'],['expenses not reducing the loss'],['expenses necessarily incurred to reduce the suspension'],['itemized justification']),
 P('PB-COMM-INVENTORY','commercial_bi','commercial_bi','Commercial inventory damage',
   ['inventory loss valuation disputed'],['inventory records','salvage assessment'],['covered inventory loss','salvageable/overstated'],['inventory count + salvage review'],['valuation basis (cost vs selling price)?'],['valuation basis judgment'],['salvageable inventory claimed as total'],['records support the loss count and valuation basis'],['inventory documentation']),
 P('PB-COMM-EQUIPMENT','commercial_bi','commercial_bi','Equipment damage',
   ['equipment repair vs replacement disputed'],['equipment inspection','repairability'],['covered equipment damage','pre-existing/wear'],['equipment diagnostic','repair-vs-replace analysis'],['equipment-breakdown vs property coverage?'],['cause allocation'],['pre-existing wear/mechanical breakdown'],['covered peril caused the equipment damage'],['diagnostic reports']),
 P('PB-COMM-REPAIR-SCOPE','commercial_bi','commercial_bi','Commercial repair scope',
   ['commercial repair scope/cost disputed'],['independent commercial estimate','code requirements'],['reasonable scope','inflated scope'],['line-item reconciliation','code-upgrade review'],['Ordinance & Law / code-upgrade coverage?'],['commercial pricing variance'],['scope exceeds necessary repair'],['independent estimate + code requirements justify the scope'],['independent commercial estimate']),
]
# attach historical source references from the issue data (mechanism + any denial-ground signal)
issues=[json.loads(l) for l in open(os.path.join(D,'claim_issues.jsonl'),encoding='utf-8')] if os.path.exists(os.path.join(D,'claim_issues.jsonl')) else []
cases_by_mech=collections.defaultdict(set)
for i in issues:
    if (i.get('carrier_position') or {}).get('documented'): cases_by_mech[i['damage_mechanism']].add(i['parent_case'])
mapping=[]
for p in PB:
    m=p['applicable_mechanisms'][0]
    refs=sorted(cases_by_mech.get(m,set()))[:10]
    p['historical_source_references']=refs
    if refs: p['knowledge_category']='general_domain_knowledge + historical_source_references (still requires expert review)'
    mapping.append({'playbook_id':p['playbook_id'],'applicable_mechanisms':p['applicable_mechanisms'],'linked_case_count':len(refs),'linked_cases':refs})
with open(os.path.join(D,'claim_strategy_playbooks.jsonl'),'w',encoding='utf-8') as f:
    for p in PB: f.write(json.dumps(p,ensure_ascii=False)+'\n')
with open(os.path.join(D,'playbook_issue_mapping.jsonl'),'w',encoding='utf-8') as f:
    for m in mapping: f.write(json.dumps(m,ensure_ascii=False)+'\n')
cat=collections.Counter(p['loss_category'] for p in PB)
print('PLAYBOOKS',len(PB),'| by category',dict(cat),'| with historical refs',sum(1 for p in PB if p['historical_source_references']))
