# -*- coding: utf-8 -*-
"""v1.2.1 Phase 6 - extract reusable claim intelligence from the propositions. Produces recurring,
cross-case patterns with REAL counts and example proposition ids (never invented counts). Five files:
technical_lessons, investigation_lessons, estimate_dispute_lessons, legal_intelligence, and a combined
reusable_claim_intelligence index. All marked researcher_derived / AI_DERIVED (pattern mining, not a
court holding or an expert opinion)."""
import os, sys, re, json, collections
FULL=sys.argv[1]; OUT=sys.argv[2]
props=[json.loads(l) for l in open(FULL,encoding='utf-8')]
# indicator phrases we count honestly across cases
TECH_IND={'granule loss':r'granule loss','mat fracture':r'mat fractur','hail spatter/bruising':r'spatter|bruis',
 'creased/torn shingles (wind)':r'creas|torn shingle|lifted shingle','moisture reading':r'moisture (reading|content|level)',
 'soot/char (fire)':r'soot|char\b|smoke residue','corrosion':r'corros','cracking (structural)':r'\bcrack',
 'wear and tear / deterioration':r'wear and tear|deterioration','pre-existing / age':r'pre-?exist|aged|end of (useful )?life'}
INV_IND={'site inspection / visit':r'site (visit|inspection)|upon inspection|physically inspect',
 'photo documentation':r'photograph|photo \d|figure \d','lab / testing':r'laborator|test(ing|ed)|sample',
 'weather data review':r'weather (data|report|station)|NOAA|meteorolog','engineering report':r'engineering (report|analysis)|forensic'}
EST_IND={'Xactimate estimate':r'xactimate','RCV vs ACV / depreciation':r'\bRCV\b|\bACV\b|depreciat|replacement cost|actual cash value',
 'overhead & profit dispute':r'overhead and profit|\bO&P\b','scope / line-item dispute':r'line item|scope of (repair|work)|omitted'}
def mine(group, inds, kind, prefix):
    rows=[]; i=0
    for label,pat in inds.items():
        hits=[p for p in props if p['statement_type'] in group and re.search(pat,p['factual_or_technical_statement'],re.I)]
        cases=sorted(set(p['case_id'] for p in hits))
        if not hits: continue
        i+=1
        rows.append({'lesson_id':'%s-%03d'%(prefix,i),'category':kind,'indicator':label,
          'observed_in_propositions':len(hits),'observed_in_cases':len(cases),
          'example_proposition_ids':[p['proposition_id'] for p in hits[:5]],
          'example_cases':cases[:5],
          'reusable_note':'Recurring %s signal seen across the historical set; use as an investigative prompt, VERIFY against the live claim\'s own facts.'%kind.replace('_',' '),
          'knowledge_category':'researcher_derived','verification_status':'AI_DERIVED'})
    return rows
tech=mine({'ENGINEER_OPINION','INSPECTION_OBSERVATION','EXPERT_OPINION','CARRIER_STATEMENT'},TECH_IND,'technical','CE-TECH')
inv=mine({'INSPECTION_OBSERVATION','ENGINEER_OPINION','EXPERT_OPINION'},INV_IND,'investigation','CE-INV')
est=mine({'ESTIMATE_FINDING','CARRIER_STATEMENT'},EST_IND,'estimate_dispute','CE-EST')
# legal intelligence: real counts of court findings / procedural rulings / outcomes, with examples
legal=[]; li=0
for lab,grp in [('court_finding',{'COURT_FINDING'}),('procedural_ruling',{'COURT_PROCEDURAL_RULING'}),('documented_outcome',{'DOCUMENTED_OUTCOME'})]:
    hits=[p for p in props if p['statement_type'] in grp]
    cases=sorted(set(p['case_id'] for p in hits))
    if not hits: continue
    li+=1
    legal.append({'lesson_id':'CE-LEG-%03d'%li,'category':'legal_intelligence','type':lab,
      'observed_in_propositions':len(hits),'observed_in_cases':len(cases),
      'example_proposition_ids':[p['proposition_id'] for p in hits[:6]],
      'note':'Extracted from filed court documents; a %s is the court/docket\'s statement, NOT the carrier\'s position and NOT legal advice. Confirm precedential/binding status per jurisdiction.'%lab.replace('_',' '),
      'knowledge_category':'court_finding' if lab!='documented_outcome' else 'source_confirmed','verification_status':'SOURCE_EXTRACTED'})
def dump(name,rows):
    with open(os.path.join(OUT,name),'w',encoding='utf-8') as f:
        for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
dump('technical_lessons.jsonl',tech); dump('investigation_lessons.jsonl',inv)
dump('estimate_dispute_lessons.jsonl',est); dump('legal_intelligence.jsonl',legal)
combined=tech+inv+est+legal
dump('reusable_claim_intelligence.jsonl',combined)
print('REUSABLE INTEL: technical',len(tech),'| investigation',len(inv),'| estimate',len(est),'| legal',len(legal),'| total',len(combined))
