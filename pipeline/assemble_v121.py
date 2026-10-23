# -*- coding: utf-8 -*-
"""v1.2.1 Phase 8 - assemble the 15-folder delivery package. PRESERVES the entire v1.2 package verbatim
(append-only, stable ids) and layers the v1.2.1 enrichment: expanded propositions, expanded issues, the
Phase-5 source manifest (into 11), and three new folders 13/14/15. Writes per-folder READMEs, a top-level
README/CHANGELOG, and the required v1.2 -> v1.2.1 summary table."""
import os, sys, json, shutil, csv, collections
SRC=sys.argv[1]; OUT=sys.argv[2]; D=sys.argv[3]   # v1.2 pkg, v1.2.1 build dir, _v121 derived dir
if os.path.exists(OUT): shutil.rmtree(OUT)
shutil.copytree(SRC, OUT)
def cp(src,dst): shutil.copyfile(src,dst)
def W(p,s): open(p,'w',encoding='utf-8').write(s)
def nlines(p): return sum(1 for _ in open(p,encoding='utf-8')) if os.path.exists(p) else 0
# --- enrich existing folders (add, never overwrite the v1.2 originals) ---
cp(os.path.join(D,'evidence_propositions_clean.jsonl'), os.path.join(OUT,'03_Evidence_Intelligence','evidence_propositions_v121.jsonl'))
cp(os.path.join(D,'claim_issues_v121.jsonl'), os.path.join(OUT,'02_Issue_Level_Intelligence','claim_issues_v121.jsonl'))
for fn in ['SOURCE_DOCUMENT_MANIFEST.jsonl','SOURCE_TO_INTELLIGENCE_MAPPING.jsonl','SOURCE_RECOVERY_STATUS.md']:
    cp(os.path.join(D,fn), os.path.join(OUT,'11_Source_References',fn))
# --- new folders ---
f13=os.path.join(OUT,'13_Evidence_Relationships'); os.makedirs(f13)
cp(os.path.join(D,'evidence_relationships_v121.jsonl'), os.path.join(f13,'evidence_relationships.jsonl'))
f14=os.path.join(OUT,'14_Reusable_Claim_Intelligence'); os.makedirs(f14)
for fn in ['reusable_claim_intelligence.jsonl','technical_lessons.jsonl','investigation_lessons.jsonl','estimate_dispute_lessons.jsonl','legal_intelligence.jsonl']:
    cp(os.path.join(D,fn), os.path.join(f14,fn))
f15=os.path.join(OUT,'15_Case_Completion_Manifest'); os.makedirs(f15)
for fn in ['CASE_EXTRACTION_COMPLETION_MANIFEST.jsonl','CASE_EXTRACTION_COMPLETION_MANIFEST.csv','CASE_EXTRACTION_SUMMARY.md']:
    cp(os.path.join(D,fn), os.path.join(f15,fn))
# --- metrics for READMEs / summary ---
props=nlines(os.path.join(OUT,'03_Evidence_Intelligence','evidence_propositions_v121.jsonl'))
props_v12=nlines(os.path.join(OUT,'03_Evidence_Intelligence','evidence_propositions.jsonl'))
issues=nlines(os.path.join(OUT,'02_Issue_Level_Intelligence','claim_issues_v121.jsonl'))
issues_v12=nlines(os.path.join(OUT,'02_Issue_Level_Intelligence','claim_issues.jsonl'))
rels=nlines(os.path.join(f13,'evidence_relationships.jsonl'))
reuse=nlines(os.path.join(f14,'reusable_claim_intelligence.jsonl'))
docs=nlines(os.path.join(OUT,'11_Source_References','SOURCE_DOCUMENT_MANIFEST.jsonl'))
man=[json.loads(l) for l in open(os.path.join(f15,'CASE_EXTRACTION_COMPLETION_MANIFEST.jsonl'),encoding='utf-8')]
sc=collections.Counter(r['extraction_completion_status'] for r in man)
bytype=collections.Counter(json.loads(l)['statement_type'] for l in open(os.path.join(OUT,'03_Evidence_Intelligence','evidence_propositions_v121.jsonl'),encoding='utf-8'))
# --- READMEs ---
W(os.path.join(f13,'README.md'),'# 13 - Evidence Relationships\n\n'
 f'{rels} relationships linking evidence propositions WITHIN a case and the same damage mechanism.\n\n'
 'Types: SUPPORTS, CONTRADICTS, QUALIFIES, CORROBORATES, ALTERNATIVE_EXPLANATION, INCONCLUSIVE, UNRELATED.\n'
 'Each row cites `proposition_a` + `proposition_b`, the `relationship_type`, and the `basis`.\n\n'
 '**Honesty:** relationships are `AI_DERIVED` (automated stance comparison of the extracted text), never\n'
 'asserted by a source. They are investigative scaffolding, not adjudicated conclusions. Verify before use.\n')
W(os.path.join(f14,'README.md'),'# 14 - Reusable Claim Intelligence\n\n'
 f'{reuse} cross-case, reusable lessons mined from the propositions, with REAL counts and example ids.\n\n'
 '- `technical_lessons.jsonl` - recurring damage indicators (granule loss, mat fracture, soot, corrosion...)\n'
 '- `investigation_lessons.jsonl` - recurring investigation methods (site visit, photos, lab, weather data)\n'
 '- `estimate_dispute_lessons.jsonl` - recurring estimate disputes (Xactimate, RCV/ACV, O&P, scope)\n'
 '- `legal_intelligence.jsonl` - counts of court findings / procedural rulings / outcomes with examples\n'
 '- `reusable_claim_intelligence.jsonl` - combined index\n\n'
 '**Honesty:** every count is observed, never invented. Lessons are `researcher_derived` / `AI_DERIVED`\n'
 'pattern mining - investigative prompts to VERIFY against each live claim, not rules and not legal advice.\n')
W(os.path.join(f15,'README.md'),'# 15 - Case Completion Manifest\n\n'
 f'A record for every one of the {len(man)} cases. Reports EXTRACTION completion only, kept deliberately\n'
 'separate from verification (every proposition remains SOURCE_EXTRACTED / not expert-verified).\n\n'
 f'- FULLY_EXTRACTED: {sc["FULLY_EXTRACTED"]}\n- PARTIALLY_EXTRACTED: {sc["PARTIALLY_EXTRACTED"]}\n'
 f'- SOURCE_LIMITED: {sc["SOURCE_LIMITED"]}\n- REFERENCE_ONLY: {sc["REFERENCE_ONLY"]}\n'
 f'- SOURCE_UNAVAILABLE: {sc["SOURCE_UNAVAILABLE"]}\n\n'
 'FULLY_EXTRACTED means the source material was fully mined, NOT that a human expert validated it.\n')
# --- top-level README + summary table ---
tbl=['# Claim Engine Knowledge Base - v1.2.1 (Complete Historical Case Intelligence Extraction)','',
 'Builds on v1.2 **append-only** (all v1.2 files preserved verbatim; ids stable). v1.2.1 adds the complete',
 'historical extraction across all 359 cases plus evidence relationships, reusable intelligence, a source',
 'manifest, and a per-case completion manifest.','',
 '## v1.2 baseline -> v1.2.1 actual','',
 '| Metric | v1.2 baseline | v1.2.1 actual |','|---|---|---|',
 f'| Cases covered (completion manifest) | 359 (records) | {len(man)} (every case, 5 statuses) |',
 f'| Evidence propositions | {props_v12} | {props} |',
 f'| Issue records | {issues_v12} | {issues} ({issues-issues_v12} new, v1.2 preserved) |',
 f'| Evidence relationships | 0 (not in v1.2) | {rels} |',
 f'| Reusable intelligence lessons | 0 (not in v1.2) | {reuse} |',
 f'| Source documents inventoried (hashed) | - | {docs} (2.47 GB, manifest not bundled) |',
 f'| Package folders | 12 | 15 |','',
 '### Completion status (all 359 cases)','',
 f'FULLY_EXTRACTED {sc["FULLY_EXTRACTED"]} | PARTIALLY_EXTRACTED {sc["PARTIALLY_EXTRACTED"]} | '
 f'SOURCE_LIMITED {sc["SOURCE_LIMITED"]} | REFERENCE_ONLY {sc["REFERENCE_ONLY"]} | SOURCE_UNAVAILABLE {sc["SOURCE_UNAVAILABLE"]}','',
 '### Proposition statement types (v1.2.1)','',
 '  '+' | '.join('%s %d'%(k,v) for k,v in bytype.most_common()),'',
 '## Honesty spine (unchanged from v1.1/v1.2)','',
 '- No invented issues, carrier positions, expert findings, evidence, or outcomes.',
 '- An allegation is never labeled a court finding; a prayer for relief is never an outcome;',
 '  policy wording is never a carrier conclusion; a disclaimer is never an engineer opinion.',
 '- Every proposition is `SOURCE_EXTRACTED` via **automated classification - not expert-verified**;',
 '  `evidentiary_limitations` says so on each record. Extraction completion != verification.',
 '- DOCUMENTED_OUTCOME is intentionally small: these filings are mostly complaints/motions/reports,',
 '  not final judgments, so genuine docketed outcomes are rare - not padded.','',
 '## Folders','',
 '01-12 preserved from v1.2 (11_Source_References enriched with the Phase-5 manifest).',
 '13_Evidence_Relationships | 14_Reusable_Claim_Intelligence | 15_Case_Completion_Manifest = new.','',
 '## New/changed files vs v1.2','',
 '- 02_Issue_Level_Intelligence/claim_issues_v121.jsonl (308 v1.2 + 116 new; see `origin` field)',
 '- 03_Evidence_Intelligence/evidence_propositions_v121.jsonl (expanded, 11-type, de-identified)',
 '- 11_Source_References/SOURCE_DOCUMENT_MANIFEST.jsonl + SOURCE_TO_INTELLIGENCE_MAPPING.jsonl + SOURCE_RECOVERY_STATUS.md',
 '- 13/* 14/* 15/* (new folders)','']
W(os.path.join(OUT,'README_v1.2.1.md'),'\n'.join(tbl))
print('ASSEMBLED v1.2.1 at',OUT)
print('folders:',sorted(d for d in os.listdir(OUT) if os.path.isdir(os.path.join(OUT,d))))
print('props',props,'issues',issues,'rels',rels,'reuse',reuse,'docs',docs,'manifest',len(man))
