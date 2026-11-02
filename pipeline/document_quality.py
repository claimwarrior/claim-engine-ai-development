"""Conservative authorship classification. A court caption is not a judicial act."""
import re


def content_doctype(text):
    t = text.lower()
    # Pleadings often reproduce a full court caption and quote decisions.
    if re.search(r'^\s*(?:(?:first|second|third|fourth)\s+)?(?:amended\s+)?(?:complaint(?:\s+for\s+[^\n]+)?|petition for damages|answer and affirmative defenses)\s*$', t[:4000], re.M):
        return 'PLEADING', False, False
    judicial_title = re.search(r'\b(memorandum opinion|opinion and order|findings of fact|order granting|order denying|final judgment)\b', t[:4000])
    judicial_act = re.search(r'it is (hereby )?ordered|the court (finds|concludes|holds)|we (affirm|reverse|vacate|remand)', t)
    judicial_signature = re.search(r'(united states|u\.?s\.?) (district|magistrate|circuit) judge|signed by (judge|honorable)|/s/[^\n]{0,80}judge', t)
    if judicial_title and judicial_act and judicial_signature:
        return 'COURT_DECISION', True, False
    if re.search(r'(dear (insured|policyholder)|your claim (number|no\.|#))', t) and re.search(
            r'coverage (determination|decision)|your claim.{0,40}(denied|closed)|reservation of rights', t):
        return 'CARRIER_LETTER', False, True
    if re.search(r'it is (our|my) (professional |technical )?opinion|to a reasonable degree of engineering', t):
        return 'ENGINEER_REPORT', False, False
    if re.search(r'xactimate|replacement cost value|line item|overhead and profit', t):
        return 'ESTIMATE', False, False
    if re.search(r'policy number|insuring agreement|perils insured against|endorsement', t):
        return 'POLICY', False, False
    return 'OTHER', False, False


def completeness(page_count, pages):
    """Every numbered page must have a successful text or OCR result. No 60% shortcut."""
    if page_count < 1:
        return 'INACCESSIBLE'
    complete = all(pages.get(n, {}).get('status') == 'READ' for n in range(1, page_count+1))
    if complete:
        return 'FULLY_READ'
    return 'PARTIALLY_READ' if any(p.get('status') == 'READ' for p in pages.values()) else 'OCR_FAILED'
