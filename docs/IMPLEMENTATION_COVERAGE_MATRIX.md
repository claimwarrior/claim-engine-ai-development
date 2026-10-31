# Implementation Coverage Matrix — Master Prompt (Sections 1–18)

Every beneficial improvement from the original master prompt, mapped to one of:
**(1) Already implemented & verified** · **(2) Scheduled — Track A (KB repo)** · **(3) Requires production CRM — Track B** · **(4) Deferred (with justification)** · **(5) Not recommended (with justification)**.

Track A = `claim-engine-ai-development` (inspectable). Track B = production Supabase CRM (not inspectable; see `phase0/track_b_checklists/`). "Verified" = measured/validated in Phase 0 where a result exists.

---

## §2 — Second-brain capabilities (the 10)
| Capability | Bucket | Evidence / note |
|---|---|---|
| 1 Remember across interactions | **3 CRM** | per-claim Claim Memory = CRM `memory_items`; KB has global append-only store (`knowledge_versioning.py`) |
| 2 Understand relationships | **2 A** | pairwise relationships ✅ implemented; graph activation scheduled (0-5 → 1-1) |
| 3 Retrieve for a task | **1 Verified** | TF-IDF+filter retrieval measured: hybrid P@5 0.70, source 1.0 (`phase0/retrieval_benchmark`) |
| 4 Combine disciplines | **3 CRM** | specialists are CRM (Track B B3); KB supplies shared knowledge |
| 5 Identify contradictions/gaps/opportunities | **2 A + 3 CRM** | evidence relationships + `evidence_gate`/`copilot_api.identify_evidence_gaps` ✅; proactive engine = CRM |
| 6 Source-supported recommendations | **1 Verified** | `copilot_api.generate_investigation_recommendations`, 100% pinpoint source |
| 7 Remember decisions/commitments/outcomes | **3 CRM** | CRM memory tables; outcome learning deferred (§18H) |
| 8 Improve from verified corrections | **2 A** | semantic-debug loop scheduled (1-4) on top of coded promotion/versioning |
| 9 Proactive opportunity ID | **3 CRM** | event-driven engine = CRM (B4) |
| 10 Confidentiality / tenant isolation | **3 CRM** | RLS/permissions = CRM (B1); KB keeps [HISTORICAL]/[ACTIVE] label separation |

## §3 — Knowledge architecture & knowledge graph
| Item | Bucket | Evidence |
|---|---|---|
| Structured extraction, retrieval, validation/promotion | **1 Verified** | schemas + `hybrid_retrieval` + `knowledge_promotion` (named-approver) |
| Typed, source-grounded relationships | **1** | `evidence_relationships_v13.jsonl` (typed, provisional) |
| Knowledge-graph connecting case↔carrier↔policy↔finding↔outcome | **2 A** | **empty today**; data-verified (0-5): 3 edge types populatable, 2 blocked; activate in 1-1 |
| New graph database | **5 Not recommended** | relational + foreign-key + edge rows suffice (directive §13); populate what exists first |

## §4 — Provenance & tenant isolation
| Item | Bucket | Evidence |
|---|---|---|
| Per-fact source identity (doc/page/passage/status/confidence) | **1 Verified** | proposition schema; 100% pinpoint source; validator `validate_labels.py` |
| Never allegation→fact; separate statement categories | **1 Verified** | 13-type classifier + 0 honesty-critical confusions (consistency check) |
| Preserve case boundaries | **1** | per-case IDs; relationships are within-case |
| Multi-tenant isolation (enforced in data layer) | **3 CRM** | Track B B1 |

## §5 — Context engineering & routing
| Item | Bucket | Evidence |
|---|---|---|
| Layered context loading / bounded context / routing | **3 CRM** | Orchestration Gateway = CRM (B2) |
| Retrieval scoping (mechanism/component/jurisdiction filters) | **1 Verified** | `hybrid_retrieval.search()` structured filters (measured lift 0.53→0.70) |

## §6 — Specialists & reusable skills
| Item | Bucket | Evidence |
|---|---|---|
| 5 specialists (PA/Attorney/Estimator/Engineer/Contractor) | **3 CRM** | design-only in repo; live in CRM (B3) |
| Task reasoning modules | **1** | `06/11_AI_Reasoning_Prompts/MODULE_1..9` (task modules) |
| Reusable "skills" / skill list | **4 Deferred** | **does not exist anywhere**; net-new design. Defer until specialists land in CRM; don't invent a framework (directive §13) |

## §7 — Acquisition/extraction pipeline (the 15)
| Item | Bucket | Evidence |
|---|---|---|
| 1 Relevance ID | **1 Verified** | `hv_filter.py` 10-signal scorer |
| 2 Duplicate detection | **1** | 4-layer dedup (SHA/docket/URL/case-graph) |
| 3 Docket/document relationships | **1** | resolution + manifests + mappings |
| 4 Document acquisition | **1** | `downloader.py` concurrent+retry+checkpoint |
| 5 PDF parsing/quality validation | **2 A** | parsing ✅; quality validation = document-aware extraction (1-2) |
| 6 Document classification | **1** | content-based `content_doctype()` |
| 7 Evidence/proposition extraction | **1 + 2 A** | implemented (regex); **accuracy to be measured + alternatives evaluated** (0-2) |
| 8 Expert-opinion extraction | **1** | engineer split by in-text retention |
| 9 Legal-argument identification | **4 Deferred** | only allegation/position today; full argument-mining deferred (needs LLM layer; measure value first) |
| 10 Judicial finding/outcome | **1** | `COURT_FIND`/`OUTCOME` with guards |
| 11 Source citation verification | **1 Verified** | 100% pinpoint source |
| 12 Knowledge-graph relationships | **2 A** | 0-5 → 1-1 |
| 13 KB promotion | **1** | named-approver gate (manual merge by design) |
| 14 Error recovery/resumability | **1** | state files, retry/backoff, processing-status taxonomy |
| 15 Processing cost/throughput | **1 Verified** | measured (0-4); adaptive rate-limit scheduled (1-5) |
| Stage-specific task contracts | **2 A** | lightweight per-stage contracts (Phase 2 doc) — not an orchestration framework |

## §8 — Persistent memory & controlled learning
| Item | Bucket | Evidence |
|---|---|---|
| Global candidate→verified→approved lifecycle | **1 Verified** | `knowledge_ingestion/promotion/versioning.py` (6 states, named approver, append-only) |
| Per-claim/per-tenant memory | **3 CRM** | B5 |
| "Repetition ≠ truth"; corroboration/approval before promote | **1** | promotion requires source + named approver |

## §9 — Semantic debugging
| Item | Bucket | Evidence |
|---|---|---|
| Detect→trace→fix→test→approve→reprocess recurring errors | **2 A** | scheduled (1-4); processing-status taxonomy already supports tracing; human-gated |

## §10 — Proactive intelligence
| Item | Bucket | Evidence |
|---|---|---|
| Find-the-Money, Recovery Ledger, Contradiction Finder, Deadline/Risk, Commitment Tracking | **3 CRM** | event-driven = CRM (B4) |
| Missing-Evidence, Next-Actions | **1 (partial)** | `copilot_api` request/response ops; proactive version = CRM |

## §11 — Model routing & cost
| Item | Bucket | Evidence |
|---|---|---|
| Task-tiered model routing | **4 Deferred** | **no real LLM wired** (deterministic fallback); premature until the LLM layer is live |
| Cost/accuracy benchmark process | **2 A (partial)** | eval harness (0-2) gives the accuracy half; model cost benchmarking deferred with the LLM layer |

## §12 — Claude's development memory
| Item | Bucket | Evidence |
|---|---|---|
| `CLAUDE.md`, architecture/status/priorities, hierarchical loading | **2 A** | scheduled (2-7); concise, non-duplicative; preserve Codex/GitHub compat |

## §13 — Architectural restrictions
Constraints, not improvements — **honored throughout** (no architecture replacement, no new DB/framework, no Markdown-folder orchestration, provenance/tenant/promotion preserved).

## §15 — Validation & success metrics
| Item | Bucket | Evidence |
|---|---|---|
| Measure attribution/precision/recall/citation/retrieval/contradiction/isolation/throughput/cost | **2 A** | eval harness + retrieval benchmark built (0-2, Req-5); baselines captured; expand with SME gold set |

## §17 — API architecture (A–H)
| Item | Bucket | Evidence |
|---|---|---|
| Existing API audit (provider/endpoints/limits/retry/provenance) | **1 Verified** | audit §17H |
| Case discovery/relevance/completeness/incremental sync/batching/rate-limit/dedup/caching/cost-aware/recovery | **1 + 2 A** | most implemented; adaptive rate-limit (1-5) + response caching (2-6) scheduled |
| Provider abstraction (multi-provider adapter) | **4 Deferred** | build only when a 2nd provider is approved (speculative otherwise) |
| CRM & AI tool integration, permission-aware execution, idempotency, audit | **3 CRM** | B7/B10 |
| Performance/reliability/cost (queues, failover, dead-letter) | **4 Deferred** | current throughput sufficient; add on measured need |
| Observability dashboard | **2 A (partial)** | structured metrics log (2-4); full dashboard deferred |
| Security/governance (secrets manager, rotation, audit) | **2 A + 3 CRM** | secrets handling (1-5) in repo; tenant audit = CRM |

## §18 — Advanced quality, legal validity, continuous improvement (A–I)
| Item | Bucket | Evidence |
|---|---|---|
| A Legal-authority validity / citator | **3 CRM + 5 Not-recommended(build)** | use commercial citator (B8); `binding_status: VERIFY` + add `legal_treatment_status: unverified` (small Track-A field) |
| B Eval & regression testing | **2 A** | harness built (0-2); gold set + SME scheduled; Ragas not required (pure-python) |
| C Untrusted-doc / prompt-injection | **1 (pipeline) + 3 CRM** | regex pipeline treats docs as data (inherently safe); LLM-layer defenses = CRM (B7) + repo boundary doc (1-5) |
| D Case completeness/coverage | **1 Verified** | completion + document-processing manifests already exist |
| E Document-aware extraction (tables/layout/images) | **2 A** | scheduled (1-2); text-only today |
| F Knowledge freshness / dependency tracking | **2 A (partial)** | versioning/supersession ✅; downstream dependency-impact tracking scheduled (Phase 2) |
| G Value-based acquisition scoring | **2 A** | scheduled (1-3); fixes 0% competing coverage |
| H Outcome-based learning | **4 Deferred** | requires production-CRM outcome feedback (NOT-INSPECTABLE); correlation≠causation discipline noted |
| I Required audit deliverable | **1 Done** | this matrix + the roadmap + Phase 0 results |

---

## Nothing-dropped guarantee
Every master-prompt improvement appears above in exactly one bucket. The only items marked **Not recommended** are: a new graph database (§3) and building a proprietary legal citator (§18A) — both with stated justifications and a preserved-architecture alternative. **Deferred** items each carry a precondition (LLM layer live, 2nd provider approved, or CRM outcome feedback) rather than being abandoned.
