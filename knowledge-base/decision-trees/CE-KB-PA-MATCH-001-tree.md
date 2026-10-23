# Decision Tree — CE-KB-PA-MATCH-001 (Matching / discontinued materials)

**Orientation:** pro-policyholder (secure full-surface replacement where a patch won't match). **Legend:** REVIEW / STOP-INSUFFICIENT / CLOSE.

```
N0  TRIGGER: partial damage to a continuous surface with undamaged portions remaining
      -> N1

N1  POLICY CHECK (DO THIS FIRST): matching/mismatch exclusion or matching sublimit on the policy?
      none                 -> N2
      non-matching exclusion -> N1a
      matching sublimit (e.g., FL 1% Coverage A) -> N1b

N1a DECISION: validly-attached, enforceable non-matching exclusion?
      enforceable in this state -> CLOSE-CARRIER-MAY-BE-RIGHT (be candid)
      enforceability contested  -> R3 (counsel)

N1b DECISION: matching recovery capped by the sublimit.
      verify attachment + state enforceability -> R3 if contested
      -> CLOSE-LIMITED (recover up to the cap; be candid about the cap)

N2  RULE CHECK: identify the governing STATE standard (exact text).
      line-of-sight (IA/VT)          -> N3 (scope = within line of sight)
      'in the area'/uniform (KY+NAIC) -> N3 (scope = the 'area'; KY = whole roof)
      'reasonably comparable' (OH)    -> N3 (tolerates more mismatch)
      no rule -> policy + case law     -> N2a
      WRONG rule cited (LOS in non-LOS state) -> correct it (can under-pay)

N2a DECISION (no-rule state): policy says "damaged portion only" + unambiguous?
      yes -> CLOSE-CARRIER-MAY-BE-RIGHT (likely only damaged portion; Weiler/Enwereji/All Saints)
      ambiguous / pro-match case law (Windridge/Cedar Bluff) -> N3 -> R3

N3  MATCH-AVAILABILITY CHECK: is a conforming replacement actually available?
      same make/model/profile still produced -> N3a
      discontinued / profile-changed / unavailable -> N4
      unknown -> STOP-INSUFFICIENT: order ITEL/manufacturer/supplier proof -> back to N3

N3a DECISION: match available (aging/fading alone, KY: doesn't defeat).
      -> CLOSE-NO-MATCHING (patch/slope only; match the SKU by color code)

N4  TIMING CHECK (ACV posture): is this ACV with no repairs performed, in FL/TX-type jx?
      yes -> N4a
      RCV / repairs performed or intended -> N5

N4a DECISION: Vazquez/Ross - mismatch may not be payable until repairs performed.
      -> CLOSE-DEFER (advise on repair timing; not an immediate owed amount)

N5  SCOPE: map each line-of-sight/'area'; define full-surface scope (slope/elevation/whole roof per rule).
      -> N6

N6  FINANCIAL STRUCTURE: full-surface replacement; attach overlaps WITHOUT double-counting
      (O&L on expanded scope, ~20% O&P, consequential damage incurred performing the match).
      Note: 'full roof' and 'matching' are often the SAME dollars - do not sum.
      appraisal/coverage dispute? -> R2 (appraisal, state-dependent) / R3 (counsel)
      -> CLOSE-DEMAND-SUPPORTED

REVIEW NODES
  R2 appraisal (scope/amount, state-dependent - Klass CT routes matching to appraisal)
  R3 counsel (endorsement enforceability, unsettled state law, coverage dispute)

REEVALUATION TRIGGERS
  - new ITEL/manufacturer discontinuation evidence -> re-enter N3
  - endorsement discovered later -> re-enter N1
  - state rule/endorsement change -> re-enter N2
```

**Insufficient-evidence rule:** never assert full-surface replacement without (a) the correct governing rule confirmed (N2) and (b) discontinuation/unavailability proof (N3). Citing the line-of-sight myth in a non-LOS state can *reduce* the homeowner's recovery.
