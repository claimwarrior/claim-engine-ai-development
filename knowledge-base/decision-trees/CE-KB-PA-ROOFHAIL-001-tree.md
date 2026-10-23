# Decision Tree — CE-KB-PA-ROOFHAIL-001 (Hail: replace vs. repair)

**Orientation:** pro-policyholder (secure justifiable, approvable replacement). **Traversal:** start at N0; each node has conditions → next node. `REVIEW` = route to a human/specialist. `STOP-INSUFFICIENT` = cannot conclude on current evidence. `CLOSE` = terminal outcome.

```
N0  TRIGGER: hail loss + roof-damage findings and/or carrier repair/partial scope
      -> N1

N1  EVIDENCE CHECK: storm corroboration (NOAA/HailTrace, DOL, stone size >=1in)?
      yes            -> N2
      no / marginal  -> N1a

N1a STOP-INSUFFICIENT: no storm corroboration.
      action: obtain storm data before asserting hail causation.
      if still none AND no soft-metal collateral -> CLOSE-NOT-HAIL (pivot to other perils)

N2  EVIDENCE CHECK: per-slope test squares document MAT FRACTURE (not just granule loss)?
      yes            -> N3
      surface-only   -> N2a
      ambiguous/SBS  -> R1 (REVIEW: forensic engineer, desaturation/magnification)

N2a ALT-EXPLANATION GATE: is it wear/aging / blister rash / defect / foot traffic / old hail?
      likely wear/defect   -> CLOSE-CARRIER-MAY-BE-RIGHT
                              (hail replacement NOT supported; be candid;
                               evaluate GAF exposed-asphalt service-life ONLY if asphalt actually exposed)
      exposed asphalt w/ service-life basis -> R1 (REVIEW: engineer confirm)

N3  CORROBORATION CHECK: soft-metal collateral + directional consistency + storm-date match?
      yes            -> N4
      no             -> R1 (REVIEW: strengthen causation before demand)
      opposite-slope -> flag TWO-STORM question -> R1

N4  REPAIRABILITY CHECK: exact shingle discontinued? seal-strip disturbance? brittleness?
      discontinued / repair impractical -> N5 (full slope/roof)
      confined + matching available     -> N4a

N4a DECISION: confined recent damage, one plane, matching shingle available
      -> CLOSE-REPAIR-SUPPORTED (slope/section repair; still pursue code/collateral if applicable)

N5  COVERAGE CHECK: cosmetic-damage endorsement on policy?
      yes -> route to CE-KB-DISPUTE-COSMETIC-001 (then return)
      no  -> N6

N6  DECISION: full slope/roof replacement supported.
      attach overlays (do NOT double-count): matching (CE-KB-PA-MATCH-001),
      code/O&L (CE-KB-CODE-ROOFOL-001), O&P, recoverable depreciation, detach/reset, collateral.
      -> N7

N7  FINANCIAL STRUCTURE: set potential -> evidence_supported (per-slope docs + discontinuation)
      -> requested -> (carrier) approved -> recovered (on completion + released depreciation)
      amount dispute only? -> R2 (REVIEW: appraisal, CE-KB-ATT-APPRAISAL-001)
      coverage denied?     -> R3 (REVIEW: counsel)
      -> CLOSE-DEMAND-SUPPORTED

REVIEW NODES
  R1 forensic engineer (causation/mat fracture/brittleness)
  R2 appraisal (amount, not coverage)
  R3 counsel (coverage denial / bad faith)

REEVALUATION TRIGGERS
  - new storm data or engineer report -> re-enter at N2/N3
  - carrier supplement or re-inspection -> re-enter at N6
```

**Insufficient-evidence rule:** never advance past N2 to a replacement demand without per-slope mat-fracture evidence; a single zero-hit square does not close N2 (sampling uncertainty → R1).
