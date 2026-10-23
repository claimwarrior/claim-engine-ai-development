# -*- coding: utf-8 -*-
"""v1.3 Phase 17 - build case-intelligence records, compute the required QUALITY METRICS, and assemble
the 17-folder v1.3 Expansion knowledge package (new intelligence + v1.2.1 architecture carried forward),
a separate source-document archive, the pilot report, and the final report. Preserves v1.2.1 untouched."""
import os, sys, json, csv, shutil, collections, re, zipfile, hashlib
BASE=sys.argv[1]; V121=sys.argv[2]; OUT=sys.argv[3]   # v13 dir, v1.2.1 pkg, v1.3 build dir
I=os.path.join(BASE,'intel')
def jl(p): return [json.loads(l) for l in open(p,encoding='utf-8')] if os.path.exists(p) else []
accepted=jl(os.path.join(BASE,'ACCEPTED_CASES.jsonl'))
props=jl(os.path.join(I,'evidence_propositions_v13.jsonl'))
issues=jl(os.path.join(I,'claim_issues_v13.jsonl'))
rels=jl(os.path.join(I,'evidence_relationships_v13.jsonl'))
docman=jl(os.path.join(BASE,'SOURCE_DOCUMENT_MANIFEST.jsonl'))
docstatus=jl(os.path.join(I,'_doc_text_status.jsonl'))
reuse=jl(os.path.join(I,'reusable_claim_intelligence_v13.jsonl'))
ENG={'CARRIER_ENGINEER_OPINION','INDEPENDENT_ENGINEER_OPINION','ENGINEER_OPINION_UNSPECIFIED'}
pby=collections.defaultdict(list)
for p in props: pby[p['case_id']].append(p)
iby=collections.defaultdict(list)
for i in issues: iby[i['parent_case_id']].append(i)
# ---------- case intelligence records (01) ----------
def jurisdiction(a):
    # derive from a downloaded doc's filepath gov.uscourts.<court>.<n>
    for d in docman:
        if d['case_id']==a['case_id']:
            m=re.search(r'gov\.uscourts\.([a-z]+)\.',d.get('local_relative_path','') or d.get('original_filename',''))
            if m: return m.group(1)
    return a.get('court','') or 'unknown'
cir=[]
for a in accepted:
    cps=pby[a['case_id']]; cis=iby[a['case_id']]
    types=set(p['statement_type'] for p in cps)
    cir.append({'case_id':a['case_id'],'docket_id':a['docket_id'],'docket_number':a.get('docketNumber'),
      'court':a.get('court'),'jurisdiction':jurisdiction(a),'loss_type':a['category'],'tier':a['tier'],
      'evidence_value_score':a['evidence_value_score'],'num_source_documents':a.get('num_documents'),
      'num_issues':len(cis),'num_propositions':len(cps),
      'has_carrier_position':bool(types&{'CARRIER_STATEMENT','CARRIER_ENGINEER_OPINION'}),
      'has_engineering_evidence':bool(types&ENG),
      'has_competing_technical_evidence':any(i.get('competing_technical_evidence') for i in cis),
      'has_estimate_evidence':'ESTIMATE_FINDING' in types,
      'has_documented_outcome':bool(types&{'DOCUMENTED_OUTCOME'}) or any(i.get('documented_outcome') for i in cis),
      'has_court_finding':'COURT_FINDING' in types,
      'statement_types_present':sorted(types),'verification_status':'SOURCE_EXTRACTED','origin':'v1.3_expansion'})
# evidence value scores file (Phase 4)
evs=[{'case_id':a['case_id'],'tier':a['tier'],'evidence_value_score':a['evidence_value_score'],'evidence_types_present':a['evidence_types_present'],'num_available_docs':a.get('num_documents')} for a in accepted]
# ---------- quality metrics ----------
n=len(accepted) or 1
subst=sum(1 for c in cir if c['has_carrier_position'] or c['has_engineering_evidence'] or c['has_estimate_evidence'] or c['has_court_finding'])
qm={'accepted_cases':len(accepted),
 'pct_with_substantive_evidence':round(100*subst/n,1),
 'pct_with_documented_carrier_position':round(100*sum(c['has_carrier_position'] for c in cir)/n,1),
 'pct_with_engineering_evidence':round(100*sum(c['has_engineering_evidence'] for c in cir)/n,1),
 'pct_with_competing_technical_evidence':round(100*sum(c['has_competing_technical_evidence'] for c in cir)/n,1),
 'pct_with_estimate_evidence':round(100*sum(c['has_estimate_evidence'] for c in cir)/n,1),
 'pct_with_identifiable_outcome':round(100*sum(c['has_documented_outcome'] for c in cir)/n,1),
 'pct_propositions_with_pinpoint_source':round(100*sum(1 for p in props if p.get('document_id') and p.get('source_page'))/(len(props) or 1),1),
 'pct_intelligence_records_resolving_to_source':round(100*sum(1 for p in props if p.get('document_id') in set(d['document_id'] for d in docman))/(len(props) or 1),1)}
# ---------- assemble 17 folders ----------
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
def W(p,s): open(p,'w',encoding='utf-8').write(s)
def DUMP(folder,name,rows):
    d=os.path.join(OUT,folder); os.makedirs(d,exist_ok=True)
    open(os.path.join(d,name),'w',encoding='utf-8').write('\n'.join(json.dumps(r,ensure_ascii=False) for r in rows))
def carry(srcsub,dstfolder,note):
    s=os.path.join(V121,srcsub); d=os.path.join(OUT,dstfolder); os.makedirs(d,exist_ok=True)
    if os.path.isdir(s):
        for fn in os.listdir(s):
            if os.path.isfile(os.path.join(s,fn)): shutil.copyfile(os.path.join(s,fn),os.path.join(d,fn))
    W(os.path.join(d,'README.md'),'# %s\n\n%s\n'%(dstfolder,note))
DUMP('01_Case_Intelligence','CASE_INTELLIGENCE_RECORDS_v13.jsonl',cir)
DUMP('01_Case_Intelligence','CASE_EVIDENCE_VALUE_SCORES.jsonl',evs)
DUMP('02_Issue_Intelligence','claim_issues_v13.jsonl',issues)
DUMP('03_Evidence_Propositions','evidence_propositions_v13.jsonl',props)
DUMP('04_Evidence_Relationships','evidence_relationships_v13.jsonl',rels)
carry('04_Damage_Mechanisms','05_Damage_Mechanisms','Carried forward from v1.2.1 (stable architecture; unchanged).')
DUMP('06_Investigation_Intelligence','investigation_lessons_v13.jsonl',jl(os.path.join(I,'investigation_lessons_v13.jsonl')))
DUMP('07_Estimate_Intelligence','estimate_dispute_lessons_v13.jsonl',jl(os.path.join(I,'estimate_dispute_lessons_v13.jsonl')))
DUMP('08_Legal_Intelligence','litigation_lessons_v13.jsonl',jl(os.path.join(I,'litigation_lessons_v13.jsonl')))
DUMP('09_Strategy_Intelligence','strategy_lessons_v13.jsonl',jl(os.path.join(I,'strategy_lessons_v13.jsonl')))
DUMP('09_Strategy_Intelligence','carrier_dispute_lessons_v13.jsonl',jl(os.path.join(I,'carrier_dispute_lessons_v13.jsonl')))
DUMP('09_Strategy_Intelligence','technical_lessons_v13.jsonl',jl(os.path.join(I,'technical_lessons_v13.jsonl')))
DUMP('09_Strategy_Intelligence','reusable_claim_intelligence_v13.jsonl',reuse)
carry('05_Strategy_Playbooks','10_Strategy_Playbooks','Carried forward from v1.2.1 (stable). Extend with v1.3 lessons during merge.')
carry('06_AI_Reasoning_Prompts','11_AI_Reasoning_Prompts','Carried forward from v1.2.1. Add CARRIER_ENGINEER_OPINION vs INDEPENDENT_ENGINEER_OPINION to the statement-type enum on merge.')
carry('07_Knowledge_Retrieval','12_Knowledge_Retrieval','Carried forward from v1.2.1 (retrieval code + config, unchanged).')
carry('08_CRM_Integration_Schemas','13_CRM_Integration','Carried forward from v1.2.1 (schemas unchanged).')
# 14 source manifests
d14=os.path.join(OUT,'14_Source_Manifests'); os.makedirs(d14)
shutil.copyfile(os.path.join(BASE,'SOURCE_DOCUMENT_MANIFEST.jsonl'),os.path.join(d14,'SOURCE_DOCUMENT_MANIFEST.jsonl'))
shutil.copyfile(os.path.join(BASE,'SOURCE_TO_INTELLIGENCE_MAPPING.jsonl'),os.path.join(d14,'SOURCE_TO_INTELLIGENCE_MAPPING.jsonl'))
DUMP('14_Source_Manifests','DOCUMENT_TEXT_OCR_STATUS.jsonl',docstatus)
# read-first deliverables (Phase 9): copy the four source-mapping files
for fn in ['DOCUMENT_PROCESSING_STATUS.jsonl','CASE_TO_DOCUMENT_MAPPING.jsonl','ISSUE_TO_SOURCE_MAPPING.jsonl','EVIDENCE_SOURCE_REFERENCES.jsonl']:
    src=os.path.join(BASE,fn)
    if os.path.exists(src): shutil.copyfile(src,os.path.join(d14,fn))
procstat=jl(os.path.join(BASE,'DOCUMENT_PROCESSING_STATUS.jsonl'))
pstat=collections.Counter(x['processing_status'] for x in procstat)
ocr_needed=sum(1 for d in docstatus if d['ocr_status']=='needs_ocr')
W(os.path.join(d14,'SOURCE_ARCHITECTURE.md'),'# Source Document Architecture (v1.3)\n\nEvery document has a stable `document_id`, `case_id`, original filename, source URL, local relative path,\nSHA-256, page count, OCR status and extraction status. `SOURCE_TO_INTELLIGENCE_MAPPING.jsonl` resolves any\nproposition back to its document. Raw PDFs ship as a SEPARATE archive (Claim-Engine-v1.3-Source-Documents.zip)\nkeyed by the same document_ids. Documents needing OCR: %d of %d.\n'%(ocr_needed,len(docstatus)))
# 15 case relationships
d15=os.path.join(OUT,'15_Case_Relationships'); os.makedirs(d15)
if os.path.exists(os.path.join(BASE,'CASE_RELATIONSHIP_GRAPH.jsonl')): shutil.copyfile(os.path.join(BASE,'CASE_RELATIONSHIP_GRAPH.jsonl'),os.path.join(d15,'CASE_RELATIONSHIP_GRAPH.jsonl'))
else: W(os.path.join(d15,'CASE_RELATIONSHIP_GRAPH.jsonl'),'')
# 16 coverage
d16=os.path.join(OUT,'16_Knowledge_Coverage'); os.makedirs(d16)
shutil.copyfile(os.path.join(BASE,'KNOWLEDGE_EXPANSION_TARGET_MATRIX.csv'),os.path.join(d16,'KNOWLEDGE_EXPANSION_TARGET_MATRIX.csv'))
W(os.path.join(d16,'QUALITY_METRICS.json'),json.dumps(qm,indent=2))
# 17 dev docs + reports
d17=os.path.join(OUT,'17_Developer_Documentation'); os.makedirs(d17)
tc=collections.Counter(a['tier'] for a in accepted); cc=collections.Counter(a['category'] for a in accepted)
byt=collections.Counter(p['statement_type'] for p in props)
# source evidence counts
def cnt_hint(h): return sum(1 for d in docman if d.get('statement_hint')==h)
report=['# Claim Engine v1.3 Expansion - Pilot & Final Report','',
 '## Acquisition','',
 f'- Candidate dockets reviewed: see 16_Knowledge_Coverage; accepted = {len(accepted)}',
 f'- Accepted cases: **{len(accepted)}**',
 f'- Tier A: {tc.get("A",0)} | Tier B: {tc.get("B",0)} | Tier C: {tc.get("C",0)}',
 f'- Acquisition cost: **$0** (free RECAP is_available documents only; no PACER/paid charges)','',
 '## Case coverage (new)','',
 *[f'- {k}: {v}' for k,v in cc.most_common()],'',
 '## Source evidence (downloaded documents by type)','',
 f'- Denial/coverage letters: {cnt_hint("DENIAL_OR_COVERAGE_LETTER")}',
 f'- Engineer reports: {cnt_hint("ENGINEER_REPORT")} | Technical reports: {cnt_hint("TECHNICAL_REPORT")}',
 f'- Estimates: {cnt_hint("ESTIMATE")} | Expert reports: {cnt_hint("EXPERT_REPORT")}',
 f'- Policies: {cnt_hint("POLICY")} | Photos: {cnt_hint("PHOTOS")} | Depositions: {cnt_hint("DEPOSITION")}',
 f'- Court decisions: {cnt_hint("COURT_DECISION")}','',
 '## Knowledge extraction','',
 f'- New issue records: {len(issues)}',
 f'- Evidence propositions: {len(props)}',
 f'- Evidence relationships: {len(rels)}',
 f'- Reusable intelligence lessons: {len(reuse)}','',
 '  Proposition statement types: '+' | '.join('%s %d'%(k,v) for k,v in byt.most_common()),'',
 '## Document reading coverage (Phase 11 - read-first)','',
 f'- Documents processed: {len(procstat)}',
 f'- FULLY_READ: {pstat.get("FULLY_READ",0)} | PARTIALLY_READ: {pstat.get("PARTIALLY_READ",0)} | NOT_RELEVANT: {pstat.get("NOT_RELEVANT",0)}',
 f'- OCR_REQUIRED: {pstat.get("OCR_REQUIRED",0)} | OCR_FAILED: {pstat.get("OCR_FAILED",0)} | INACCESSIBLE: {pstat.get("INACCESSIBLE",0)}',
 f'- Cases with a carrier determination (read): {sum(1 for a in accepted if (a.get("content_flags") or {}).get("carrier_determination"))}',
 f'- Cases with engineering/expert evidence (read): {sum(1 for a in accepted if (a.get("content_flags") or {}).get("engineering"))}',
 f'- Cases with competing technical evidence (read): {sum(1 for a in accepted if (a.get("content_flags") or {}).get("competing_technical"))}',
 f'- Cases with estimate evidence (read): {sum(1 for a in accepted if (a.get("content_flags") or {}).get("estimate"))}',
 f'- Cases deferred after reading (procedural/unsupported only): {sum(1 for a in accepted if a.get("tier")=="DEFER")}',
 '  Tiers here are CONTENT-based (recomputed from read evidence), not docket-title based.','',
 '## Source traceability','',
 f'- Original documents acquired: {len(docman)}',
 f'- Documents mapped to >=1 proposition: {sum(1 for d in docman if d.get("document_id") in set(p.get("document_id") for p in props if p.get("document_id")))}',
 f'- Documents needing OCR (no text layer): {ocr_needed}','',
 '## Quality metrics','',
 *[f'- {k}: {v}' for k,v in qm.items()],'',
 '## Combined knowledge base','',
 f'- Original v1.2.1 cases: 359',
 f'- New v1.3 accepted cases: {len(accepted)}',
 f'- Combined: **{359+len(accepted)}**','',
 '## Honesty','',
 '- Speaker never inferred from filing party; engineer retaining party only where stated in text',
 '  (else ENGINEER_OPINION_UNSPECIFIED).',
 '- Phase-8 exclusions enforced (attorney/correspondence headers, prayers, policy-as-carrier,',
 '  depo-questions, allegations-as-engineering all filtered).',
 '- Every proposition is SOURCE_EXTRACTED (automated, not expert-verified); relationships/strategy',
 '  hypotheses are AI_DERIVED. Reusable lessons label Historical fact vs Transferable inference vs',
 '  General guidance vs AI-derived hypothesis.',
 '- v1.2.1 preserved untouched; this is a separate expansion dataset to be merged by the dev team.']
W(os.path.join(d17,'V1.3_FINAL_REPORT.md'),'\n'.join(report))
W(os.path.join(d17,'PILOT_REPORT.md'),'\n'.join(report))   # pilot == this batch
W(os.path.join(d17,'MERGE_INSTRUCTIONS.md'),'# Merging v1.3 into the Claim Engine KB\n\n1. IDs are namespaced (CE-CASE-*, CE-PROP3-*, CE-ISSUE3-*, CE-REL3-*, CE-DOC-*) - no collision with v1.2.1.\n2. Append v1.3 jsonl to the matching v1.2.1 folders (02/03/04 -> v1.2.1 02/03/13; 01 case records -> v1.2.1 01).\n3. Add the two new statement types to the reasoning enum: CARRIER_ENGINEER_OPINION, INDEPENDENT_ENGINEER_OPINION (plus ENGINEER_OPINION_UNSPECIFIED).\n4. Load the source archive keyed by document_id; set ocr_status=needs_ocr docs aside for OCR before extraction.\n5. Keep extraction-completion separate from verification; nothing here is expert-approved.\n')
W(os.path.join(OUT,'README_v1.3.md'),'# Claim Engine Knowledge Base - v1.3 Expansion (Evidence-First)\n\nSeparate expansion dataset built on the v1.2.1 schemas/architecture. 17 folders. New intelligence in\n01-04,06-09,14-16; v1.2.1 architecture carried forward in 05,10,11,12,13. See 17_Developer_Documentation/\nV1.3_FINAL_REPORT.md for counts and quality metrics, and MERGE_INSTRUCTIONS.md to fold into the main KB.\n\nAcquisition cost: $0 (free RECAP only). v1.2.1 left untouched.\n')
# ---------- zip knowledge package + separate source archive ----------
def zipdir(srcroot, basename, zp):
    if os.path.exists(zp): os.remove(zp)
    n=0
    with zipfile.ZipFile(zp,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for dp,_,fs in os.walk(srcroot):
            for fn in fs:
                full=os.path.join(dp,fn); arc=basename+'/'+os.path.relpath(full,srcroot).replace(os.sep,'/'); z.write(full,arc); n+=1
    return n
kn=zipdir(OUT,'Claim-Engine-Knowledge-Base-v1.3-Expansion',os.path.join(os.path.dirname(OUT),'Claim-Engine-Knowledge-Base-v1.3-Expansion.zip'))
srcn=0; srcroot=os.path.join(BASE,'source_documents')
if os.path.isdir(srcroot):
    srcn=zipdir(srcroot,'Claim-Engine-v1.3-Source-Documents',os.path.join(os.path.dirname(OUT),'Claim-Engine-v1.3-Source-Documents.zip'))
print('PACKAGE v1.3 | cases',len(accepted),'| tiers',dict(tc),'| props',len(props),'| issues',len(issues),'| rels',len(rels))
print('quality:',json.dumps(qm))
print('knowledge zip files:',kn,'| source zip files:',srcn)
