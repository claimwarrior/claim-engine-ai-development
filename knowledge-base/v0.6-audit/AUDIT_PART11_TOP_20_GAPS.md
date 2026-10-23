# PART 11 — The 20 Biggest Intelligence Gaps

Ranked by impact on Claim Engine functioning as a reliable Claims-Strategy Copilot. **Data?** = does fixing it need NEW data (N) or can existing 478-case data resolve it (E). **Pri** = P1 (blocks core function) / P2 / P3. **Effort** = S/M/L.

| # | Gap | Affected loss types | Affected cases/records | Risk to the AI | Root cause | Correction | Data? | Pri | Effort |
|---|---|---|---|---|---|---|:--:|:--:|:--:|
| 1 | **Investigation & Strategy intelligence is 94% DERIVED, not case-extracted** | all | ~459 of 478 (only 19 bespoke) | Presents templated playbook steps as if learned from cases; thin on real litigation strategy | Source = one forensic report/case; litigation conduct & outcome not in it | Expand bespoke expert narratives; mine docket entries for actual strategy (needs fuller dockets) | N (partial) | **P1** | L |
| 2 | **Photo count was inflated 2.4×; image labels unvalidated** | all | 25,737 scanned pages miscounted; 18,443 real photos unvalidated | Overstates the training asset; context-tags ≠ visual truth | Size-only classifier; tags derived from nearby text | Corrected classifier applied (PART 9); mark labels UNVALIDATED until human review | E | **P1** | S (done) / M (validation) |
| 3 | **No "retrieval by problem" index / access layer** | all | whole KB | Copilot can't look up by (loss×damage×denial×material×state) at claim time | Records exist but no index built | Build retrieval index from existing fields (PART 4 fix) | E | **P1** | M |
| 4 | **State-specific legal layer unpopulated** | all | all; 43 states present | Cannot answer state-law questions; risk of wrong-jurisdiction advice | Not researched; only VERIFY flags | State-law research module keyed to the 43 states (PART 8) | N | **P1** | L |
| 5 | **No pinpoint source citations (page/exhibit) on extracted claims** | all | all extracted claims | Weakens auditability & attorney use | Extraction stored sentence, not location | Attach {file,page} per claim (image index already has page) | E | P1 | M |
| 6 | **Carrier position is a grounds-list fallback in 217 cases** | all | 217/478 | 45% of "carrier position" is a label list, not the actual conclusion | Scanned/thin-text reports; no quotable conclusion | OCR the scanned reports to recover conclusions | E (via OCR) | P2 | M |
| 7 | **Denial LETTERS rare (21%)** | all | ~98 have denial text | Can't always cite the carrier's own denial language | Only one evidence exhibit pulled/case | Pull denial letters from dockets (fuller harvest) | N | P2 | M |
| 8 | **Independent/second estimates & disputed-line-item deltas not captured** | all | estimate present in ~312; deltas in ~0 | Can't quantify the specific valuation dispute | Single-exhibit harvest; no estimate pairing | Capture both estimates; compute line deltas | N | P2 | L |
| 9 | **Documented judicial decisions thin (9%)** | all | ~41 + 25 opinions | Few cases show how a court actually treated the dispute | Decisions are text-only, failed the image gate | Pull orders/opinions from dockets | N | P2 | M |
| 10 | **Outcome layer partial / UNCLEAR-heavy** | all | ~108 UNCLEAR pre-refine | "What wins" weakly grounded until refined | Terminating entry not always in last 8 | Pass-2 refinement (built) + presumed-settled logic | E | P1 | S (in progress) |
| 11 | **86 cases yield ZERO extracted intelligence categories** | all | 86/478 | Dead weight; retrieval noise | Scanned/thin text + weak content | OCR or deprioritize; exclude from "intelligence" count | E | P2 | S |
| 12 | **Policy-provision text rarely captured** | all | most cases | Can't quote the exact exclusion/endorsement relied on | Policies not in the exhibit set | Flag as [ACTIVE]; pull declarations/endorsements where in docket | N | P2 | M |
| 13 | **No binding-vs-persuasive legal tagging** | cross-loss/legal | 2 named authorities + 26 opinions | Risk of over-weighting a district ruling | Not modeled | Tag court level + jurisdiction + date | E | P2 | S |
| 14 | **No claim-stage modeling** | all | all | Can't tailor advice to inspection vs appraisal vs litigation | Dimension absent | Derive claim_stage enum from dispute+outcome | E | P3 | S |
| 15 | **Conflicting-expert (competing-methodology) intelligence limited** | roof/structural | ~48 | Under-covers Daubert/methodology battles | Few cases have both experts' reports | Prioritize the 48 for bespoke synthesis | E | P2 | M |
| 16 | **Playbook specific-case citations thin** | all | 8 playbooks | Playbooks cite 1–3 named cases vs "~N in library" | Built before corpus join existed | Wire each playbook to its matching CI-/EN- case IDs | E | P2 | S |
| 17 | **Material/component tags context-derived, not validated** | all | 18k photos | Over-claims visual understanding | Tags from page text, not pixels | Human-validate a sample before any training use | E | P3 | M |
| 18 | **Business-interruption / commercial-BI intelligence near-absent** | commercial_bi | only 4 cases | Cannot support BI claims | BI is a property-type, rarely primary in the harvest | Targeted BI-case acquisition (one complete pass) | N | P2 | M |
| 19 | **Scanned reports need OCR to unlock conclusions** | all | 148 photo-only + ~70 thin-text | Locks away real engineering conclusions | No OCR pass run | Run OCR on scanned-report cases | E | P2 | M |
| 20 | **Cross-loss holdings not linked into per-case retrieval** | cross-loss/legal | 26 opinions | Legal holdings orphaned from the fact cases they'd help | No holding→case linkage | Index opinion holdings by issue + link to matching cases | E | P3 | S |

## Priority summary
- **P1 (blocks core Copilot function):** #1 (derived strategy), #2 (photo/labels), #3 (retrieval index), #4 (state law), #5 (citations), #10 (outcomes).
- **Existing data resolves (no new cases):** #2, #3, #5, #6, #10, #11, #13, #14, #16, #17, #19, #20 — **12 of 20**.
- **Needs new/ fuller data:** #1(partial), #4, #7, #8, #9, #12, #18 — concentrated in *legal research* and *fuller-docket* pulls, not more case volume.

**Key takeaway:** the biggest blockers (#2, #3, #5, #10) are **fixable from existing data**; the genuinely data-limited gaps are the **state-law research** (#4) and **fuller-docket content** (denial letters, both estimates, decisions — #7/#8/#9), not a shortage of cases.
