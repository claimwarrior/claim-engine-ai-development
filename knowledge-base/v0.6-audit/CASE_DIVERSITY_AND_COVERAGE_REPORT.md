# Case Diversity & Coverage Report

Computed over the current intelligence set (n=363 cases). Outcome/geography fields reflect the outcome harvest (in progress; 453/363 dockets resolved so far).

## Loss type (primary mechanism)

- **roof_wind_hail**: 124 (34%)
- **fire_smoke**: 78 (21%)
- **water_plumbing**: 72 (20%)
- **other_losses**: 40 (11%)
- **cross_loss_legal**: 26 (7%)
- **structural_foundation**: 19 (5%)
- **commercial_bi**: 4 (1%)

## Damage subtypes present (from photo damage-tags, by category)

- **roof_wind_hail**: impact(1465), fire(1150), water(1134), rot_decay(842), wind(750), hail(533), settlement(433), corrosion(382)
- **water_plumbing**: water(944), impact(902), fire(701), rot_decay(559), wind(187), settlement(160), ponding(150), mold(139)
- **fire_smoke**: fire(834), impact(656), water(638), rot_decay(520), wind(241), settlement(236), corrosion(195), ponding(121)
- **other_losses**: impact(831), fire(500), water(470), rot_decay(347), settlement(191), ponding(138), wind(133), corrosion(124)
- **structural_foundation**: impact(352), water(254), fire(234), rot_decay(211), settlement(97), crack(89), corrosion(74), ponding(68)
- **commercial_bi**: fire(41), water(41), impact(36), rot_decay(23), settlement(12), corrosion(11), ponding(10), tear(8)
- **cross_loss_legal**: wind(3), impact(2), water(2)

## Property type

- unknown: 171
- residential: 104
- commercial: 88

## Geography (state, from federal district court id)

TX:64, FL:49, CA:36, NY:29, OK:25, IL:21, GA:19, PA:19, LA:18, MO:14, CO:13, OH:12, TN:12, NC:12, AL:9, WA:9, NJ:7, MA:7, VA:7, MS:6

States covered: 46

## Carrier concentration (top 15; auto-extracted, approximate)

- unidentified: 363

## Denial / limitation grounds

- excluded_cause: 176
- maintenance: 133
- installation_defect: 113
- wear_and_tear: 95
- pre_existing: 30
- insufficient_wind: 22
- cosmetic: 17
- no_functional_damage: 12

## Documented outcomes (harvest in progress)

- PENDING: 152
- TERMINATED_UNCLEAR: 146
- SETTLED_OR_DISMISSED_W_PREJUDICE: 127
- TERMINATED_DISMISSED_UNSPEC: 13
- DEFENDANT_JUDGMENT: 7
- PLAINTIFF_JUDGMENT: 7
- JUDGMENT_PARTY_UNCLEAR: 1

## Nature-of-suit mix (contamination/relevance check)

Insurance/contract NOS vs other. Non-insurance NOS dockets flagged for contamination review: see 500_CASE_DATA_QUALITY_AUDIT + nos review.
- 110 Insurance: 253
- Insurance: 65
- 110 Contract: Insurance: 47
- 470 Racketeer/Corrupt Organization: 11
- not_yet: 10
- 893 Environmental Matters: 6
- Contract: Insurance: 5
- 385 Prop. Damage Prod. Liability: 5
- 190 Contract: Other: 5
- 440 Civil Rights: Other: 3
- 890 Other Statutory Actions: 2
- 360 P.I.: Other: 2

## WEAK AREAS (honest gaps)

- `commercial_bi` under-represented (4 cases)
- `structural_foundation` under-represented (19 cases)
- `cross_loss_legal` under-represented (26 cases)
- Independent/second estimates and denial LETTERS are rare — harvest pulled one evidence exhibit per case, not the full docket (see PART 1).
- Documented judicial decisions are thin for docket-evidence cases (only the 25 appellate-opinion cases + any order exhibits).