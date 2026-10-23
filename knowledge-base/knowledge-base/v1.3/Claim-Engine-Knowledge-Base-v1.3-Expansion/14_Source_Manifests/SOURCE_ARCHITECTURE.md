# Source Document Architecture (v1.3)

Every document has a stable `document_id`, `case_id`, original filename, source URL, local relative path,
SHA-256, page count, OCR status and extraction status. `SOURCE_TO_INTELLIGENCE_MAPPING.jsonl` resolves any
proposition back to its document. Raw PDFs ship as a SEPARATE archive (Claim-Engine-v1.3-Source-Documents.zip)
keyed by the same document_ids. Documents needing OCR: 0 of 112.
