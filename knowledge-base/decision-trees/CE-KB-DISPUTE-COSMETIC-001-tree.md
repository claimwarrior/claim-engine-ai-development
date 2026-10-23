# Decision Tree — CE-KB-DISPUTE-COSMETIC-001 (Cosmetic-only dispute)

**Orientation:** pro-policyholder (convert a cosmetic-only denial into approved functional-damage recovery; honest where truly cosmetic). **Legend:** REVIEW / STOP-INSUFFICIENT / CLOSE.

```
N0  TRIGGER: carrier denies roof surfacing as "cosmetic only" (and/or an engineer report so finds)
      -> N1

N1  INSTRUMENT CHECK: what is actually on the policy?
      cosmetic-damage EXCLUSION      -> N2 (coverage fight)
      roof-surfacing ACV endorsement -> N1a (valuation fight, NOT coverage)
      neither                        -> N1b

N1b DECISION: no cosmetic carve-out on the policy.
      -> CLOSE-COVERED-DEFAULT (Advance Cable: cosmetic dents are direct physical loss) -> R3 to confirm

N1a DECISION: coverage exists; dispute is depreciation/roof-age.
      -> CLOSE-VALUATION (challenge excessive depreciation; not a coverage fight)

N2  TEXT CHECK: pull EXACT exclusion wording.
      has "to the same extent as it did before" (functionality clause) -> N3
      leak/penetration-triggered ("unless water penetrates") -> N2a
      (never argue against a paraphrase)

N2a DECISION: leak-triggered form + roof has NOT leaked?
      yes -> CLOSE-CARRIER-MAY-BE-RIGHT (recovery unlikely absent intrusion; be candid; check ACV angle)
      intrusion present -> N3

N3  EVIDENCE CHECK: PRESENT functional impairment shown?
      coating breach (10x magnification, corrosion pathway) -> N4
      positive seam water test (reduced shedding)           -> N4
      measurable load-capacity reduction (engineer)         -> N4
      only "shortened future lifespan"                      -> N3a
      none / coating intact + negative tests                -> N3b

N3a STOP/CLOSE: pure future-lifespan theory is legally INSUFFICIENT under present-tense language
      (Cannon Falls rejected it). Do NOT assert functional on this alone.
      -> if no present impairment can be found -> N3b

N3b CLOSE-CARRIER-MAY-BE-RIGHT: truly cosmetic + valid exclusion = replacement NOT owed.
      issue a candid "not supported" memo; protect credibility; pursue approvable parts of the claim.

N4  EXPERT CHECK: is the methodology Daubert-ready (test-based, repeatable)?
      yes -> N5
      no  -> R1 (REVIEW: retain qualified PE; ipse dixit opinion will fail)

N5  CAUSATION CHECK: tied to the insured-date storm; alternatives (old dents/defect/foot traffic) ruled out?
      yes -> N6
      no  -> R1

N6  DECISION: functional damage falls OUTSIDE the exclusion.
      push ROOF-SURFACING REPLACEMENT (RCV less recoverable depreciation).
      financial structure: potential -> evidence_supported (PE report+tests) -> requested -> approved -> recovered.
      amount dispute? -> R2 (appraisal; note scope-vs-coverage may be outside appraisal in some states)
      unsigned/unfiled endorsement (TX)? -> R3 (DOI complaint / counsel)
      coverage denied? -> R3 (counsel; litigation; bad faith where available)
      -> CLOSE-DEMAND-SUPPORTED

REVIEW NODES
  R1 forensic engineer (Daubert-ready coating/seam/load opinion)
  R2 appraisal (state-dependent arbitrability)
  R3 counsel / DOI (exclusion construction, endorsement compliance, bad faith)

REEVALUATION TRIGGERS
  - new PE report / seam-test results -> re-enter N3
  - controlling case law changes in the loss state -> re-enter N2/N3
```

**Insufficient-evidence rule:** never assert "functional" without PRESENT measurable impairment (N3); a future-lifespan-only theory fails both the engineering standard and present-tense exclusion language and damages credibility on the rest of the claim.
