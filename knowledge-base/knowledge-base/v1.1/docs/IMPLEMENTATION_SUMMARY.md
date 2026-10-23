# Claim Engine v1.1 — Implementation Summary

Actual, verified counts from the built artifacts (not inflated; issues created only where the source establishes one).

| Metric | Value |
|---|---|
| Historical cases incorporated | **359** |
| Issue-level intelligence records | **308** (39 carrier-position + 269 scope/valuation) |
| Issues with a **documented** carrier position | **92** |
| Issue → evidence links | **308** |
| Issue → issue relationships | **307** |
| Strategy playbooks | **31** (across roof/wind/hail, water/plumbing, fire/smoke, structural, commercial — 25 with historical source references) |
| Per-issue recommendations | **308** (15 CARRIER POSITION POTENTIALLY SUPPORTED, 293 INSUFFICIENT EVIDENCE, 0 CHALLENGE at the historical level — challenge requires contradicting evidence that the single exhibit does not contain) |
| Knowledge relationships | 31 (denial→mechanism→investigation→playbook) |
| Working retrieval methods | **6** functional: keyword, TF-IDF semantic, structured metadata filter, evidence-quality ranking, issue-metadata match, jurisdiction filter (embeddings path present but inactive — no deps) |
| Demonstrations executed | **5** (on real data; outputs in `demos/`) |
| **Actual LLM invoked** | **No** — no credentials in the environment; the provider-neutral adapter ran its **deterministic fallback** (structured synthesis, explicitly NOT equivalent to LLM reasoning) |

## Functional vs incomplete
**Functional now:** issue-level records; evidence-gated recommendation engine (per issue); the full reasoning pipeline (issue ID → carrier analysis → retrieval → evidence comparison → competing hypotheses → evidence-gated strategy → investigation → action plan → attorney prep); hybrid retrieval + evidence ranker; 31 playbooks; 5 claim-analysis demos; the 8-operation Copilot API; the knowledge-improvement pipeline with 6 states and human-gated promotion.

**Incomplete / planned:** an actual LLM call (needs credentials — adapter is ready); semantic embeddings (needs deps — interface ready); OCR of scanned reports (would raise the 92 documented-carrier issues materially); human-expert validation of the extracted conclusions and playbooks; per-state legal research.

## Evidence-gated behavior (the key fix)
Recommendations now depend on evidence, not a bias. In the **active-claim** demos: where the insured supplied contradicting evidence (mat fracture + NOAA; chloride residue) → **CHALLENGE SUPPORTABLE**; where none was supplied (long-term seepage; pre-existing settlement) → **CARRIER POSITION POTENTIALLY SUPPORTED** (the system concludes the carrier may be correct); unestablished → **INSUFFICIENT EVIDENCE**.

## Required before Claim Engine CRM integration
1. Wire `copilot_api.dispatch()` behind auth + per-claim authorization (tenant isolation hooks are specified, not built).
2. Provide LLM credentials to enable the narrative layer (grounding stays source-cited regardless).
3. OCR + human-expert validation to grow and certify the genuine knowledge base.
4. Per-state legal-research module to replace the VERIFY flags.
5. Keep active-claim PII inside the customer tenant; the historical KB stays public/de-identified.

## Acceptance test — met
Given a structured claim, the system returns: what happened → what the carrier says → what the evidence shows → what historical cases teach (with citations) → what's missing → what to investigate → what strategy is justified → what to do next — and can conclude the carrier may be correct. No historical record is used to establish facts about a different active claim.
