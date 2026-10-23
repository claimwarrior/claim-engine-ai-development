# -*- coding: utf-8 -*-
"""v1.2.1 Phase 9 - completeness test. 12 checks; every file must be valid, every reference resolvable,
no duplicate ids, statuses in the allowed set, source traceability intact, and de-identification clean."""
import os, sys, json, re, glob
OUT=sys.argv[1]
def jl(p): return [json.loads(l) for l in open(p,encoding='utf-8')]
P=lambda *a: os.path.join(OUT,*a)
res=[]
def chk(name, ok, detail=''):
    res.append((name,bool(ok),detail));
props=jl(P('03_Evidence_Intelligence','evidence_propositions_v121.jsonl'))
issues=jl(P('02_Issue_Level_Intelligence','claim_issues_v121.jsonl'))
rels=jl(P('13_Evidence_Relationships','evidence_relationships.jsonl'))
man=jl(P('15_Case_Completion_Manifest','CASE_EXTRACTION_COMPLETION_MANIFEST.jsonl'))
reuse=jl(P('14_Reusable_Claim_Intelligence','reusable_claim_intelligence.jsonl'))
docs=jl(P('11_Source_References','SOURCE_DOCUMENT_MANIFEST.jsonl'))
pid=set(p['proposition_id'] for p in props)
# 1 all 359 cases in manifest
chk('1 all 359 cases in completion manifest', len(man)==359, f'{len(man)} cases')
# 2 every JSONL in package parses
bad=[]
for f in glob.glob(P('**','*.jsonl'),recursive=True):
    try: jl(f)
    except Exception as e: bad.append(os.path.basename(f))
chk('2 all JSONL files valid', not bad, 'bad: '+','.join(bad) if bad else 'all parse')
# 3 no dup proposition ids
chk('3 no duplicate proposition ids', len(pid)==len(props), f'{len(props)} rows / {len(pid)} unique')
# 4 no dup issue ids
iid=[i['issue_id'] for i in issues]; chk('4 no duplicate issue ids', len(set(iid))==len(iid), f'{len(iid)} rows / {len(set(iid))} unique')
# 5 source traceability: every prop has source_document + page
tr=[p for p in props if not p.get('source_document') or not p.get('source_page')]
chk('5 every proposition has source document+page', not tr, f'{len(tr)} missing')
# 6 relationships reference existing propositions
badr=[r for r in rels if r['proposition_a'] not in pid or r['proposition_b'] not in pid]
chk('6 relationship endpoints resolve', not badr, f'{len(badr)} dangling')
# 7 new issues reference existing propositions
newi=[i for i in issues if i.get('origin')=='v1.2.1_expansion']
badi=[i for i in newi if any(x not in pid for x in i.get('supporting_evidence_proposition_ids',[]))]
chk('7 new issues cite existing propositions', not badi, f'{len(newi)} new, {len(badi)} with dangling refs')
# 8 completion statuses in allowed set
allowed={'FULLY_EXTRACTED','PARTIALLY_EXTRACTED','SOURCE_LIMITED','REFERENCE_ONLY','SOURCE_UNAVAILABLE'}
bads=[m for m in man if m['extraction_completion_status'] not in allowed]
chk('8 completion statuses valid', not bads, f'{len(bads)} invalid')
# 9 reusable-intel example ids resolve
badx=[r for r in reuse if any(x not in pid for x in r.get('example_proposition_ids',[]))]
chk('9 reusable-intel example ids resolve', not badx, f'{len(badx)} with dangling refs')
# 10 v1.2 originals preserved (files still present)
orig=['02_Issue_Level_Intelligence/claim_issues.jsonl','03_Evidence_Intelligence/evidence_propositions.jsonl',
 '01_Historical_Case_Intelligence/CLAIM_INTELLIGENCE_RECORDS.jsonl']
miss=[o for o in orig if not os.path.exists(P(*o.split('/')))]
chk('10 v1.2 originals preserved', not miss, 'missing: '+','.join(miss) if miss else 'present')
# 11 source manifest docs have hashes
nohash=[d for d in docs if len(d.get('sha256',''))!=64]
chk('11 every source doc has a sha256', not nohash, f'{len(nohash)} without hash; {len(docs)} docs')
# 12 de-identification: no obvious raw claim/policy numbers in proposition text
leak=re.compile(r'(claim|policy)\s*(no\.?|number|#)\s*[:]?\s*[A-Za-z0-9-]{5,}',re.I)
leaks=[p['proposition_id'] for p in props if leak.search(p['factual_or_technical_statement']) and '[REDACTED' not in p['factual_or_technical_statement']]
chk('12 no raw claim/policy numbers in text', not leaks, f'{len(leaks)} potential leaks')
print('='*64)
allok=True
for n,ok,d in res:
    print(('PASS' if ok else 'FAIL'),'|',n,'|',d); allok=allok and ok
print('='*64); print('RESULT:','ALL PASS' if allok else 'FAILURES PRESENT')
