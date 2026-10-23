# Merging v1.3 into the Claim Engine KB

1. IDs are namespaced (CE-CASE-*, CE-PROP3-*, CE-ISSUE3-*, CE-REL3-*, CE-DOC-*) - no collision with v1.2.1.
2. Append v1.3 jsonl to the matching v1.2.1 folders (02/03/04 -> v1.2.1 02/03/13; 01 case records -> v1.2.1 01).
3. Add the two new statement types to the reasoning enum: CARRIER_ENGINEER_OPINION, INDEPENDENT_ENGINEER_OPINION (plus ENGINEER_OPINION_UNSPECIFIED).
4. Load the source archive keyed by document_id; set ocr_status=needs_ocr docs aside for OCR before extraction.
5. Keep extraction-completion separate from verification; nothing here is expert-approved.
