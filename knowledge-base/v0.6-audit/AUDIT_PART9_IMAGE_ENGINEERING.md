# PART 9 — Image & Engineering Intelligence Review

## Headline correction (material)
The original intelligence index counted any raster ≥250×250 px as a "genuine damage photo," producing **~44,347**. Direct inspection of the embedded images (via `pdfimages` encoding/color/bit-depth, plus visual spot-checks) shows that figure **conflated scanned document pages with photographs**. Corrected classification across all 478 cases:

| Class | Count | Definition |
|---|---:|---|
| **Real damage photo** | **18,443** | color, or JPEG/DCT grayscale, not full-page-sized |
| **Scanned page** | **25,737** | 1-bit CCITT/JBIG2 fax images, or full-page-sized grayscale scans |
| Ambiguous-large | 167 | large raster, encoding inconclusive |
| Small graphic | 325,900 | logos, icons, diagram fragments, < threshold |

**Corrected genuine separable-photo count: ~18,443 (not 44,347).** 58% of the former "photo" count was scanned report pages. **330 / 478 cases** contain ≥1 separately-extractable damage photo; the remaining 148 are scanned-report-only (photos, if present, are baked into page scans and not separable without segmentation).

**Visual validation:** sampled embedded images from case07 (ProNet wind report) were 1700×2200 grayscale CCITT — i.e. scanned pages of report text, not photographs — confirming the mechanism of the over-count.

## Review against PART 9 criteria
| Requirement | Finding |
|---|---|
| Damage photos distinguished from scans/diagrams | ❌ **was NOT** (size-only); ✅ **now corrected** via encoding/color/dimension classifier (`IMAGE_CLASSIFICATION_AUDIT.csv`) |
| Visible conditions separated from causation conclusions | ⚠️ PARTIAL — image **tags are context-derived** (from surrounding page text/captions), **not vision-derived**; they indicate what the nearby text discusses, not what the pixels show |
| Expert opinions attributed to correct expert | ✅ carrier vs insured framing kept separate in `case_intelligence_records` + expert narratives; firm/PE captured per case |
| Conflicting expert opinions remain separate | ✅ represented as separate fields (carrier_position vs technical_disagreement); competing-expert cases flagged |
| Court findings not confused with expert allegations | ✅ by design — outcomes come only from documented terminating events (PART 5/outcome harvest), never from a report's assertions; filed reports labeled "one party's evidence" |
| Image captions & source pages preserved | ✅ `damage_image_labels.jsonl` keeps page number + caption/context (2,106 with explicit figure captions) |
| Material/component classifications supported | ⚠️ PARTIAL — material tags are context-derived, not confirmed from the image |
| System can identify uncertainty | ✅ `review_status = PENDING_EXPERT_REVIEW`; `label_source` records derivation |
| Image alone not used to establish coverage | ✅ coverage is driven by policy/denial-ground logic, never by an image |

## Usability assessment
- **Retrieval:** usable now for retrieval by case/page/damage-context tag (18k real photos indexed with page + context).
- **Expert review:** usable — photos are page-located and de-identified.
- **Future image-model training:** **NOT ready as ground-truth labels.** The damage/material tags are **context-derived, not validated visual labels**, and no qualified reviewer has confirmed any photo depicts the tagged condition. Using them as training labels without human validation would teach the model text-proximity, not damage. The ~18,443 real photos are a good *candidate* pool for a labeling effort, not a labeled dataset.

## Corrections
1. **Replace the photo count everywhere** with the corrected ~18,443 (done in this report; the headline count in `CARRIER_DENIAL_INTELLIGENCE.md` and memory should be annotated — the 44,347 figure is a raster-count, not a photo-count).
2. **Re-tag the image index** with the `real_photo / scanned_page / graphic` class (data produced: `IMAGE_CLASSIFICATION_AUDIT.csv`).
3. **Do not advance image tags to "labels"** until a qualified reviewer validates a sample; mark the set `UNVALIDATED_CANDIDATE_LABELS`.

## Verdict
Image intelligence: **Partially implemented, with a corrected foundation.** The photo asset is real but **~2.4× smaller than previously stated** and the labels are **context-derived, not validated**. Honest status for image-model training: **Insufficient (unvalidated labels)** until human review.
