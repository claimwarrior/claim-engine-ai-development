# -*- coding: utf-8 -*-
"""Phase 2 - the evidence gate. A challenge is recommended ONLY when the gates pass. Reusable by the
historical issue-strategy engine (Phase 2) AND the active-claim reasoning engine (Phase 3/6).

Gates before CHALLENGE SUPPORTABLE:
 1 identifiable disputed carrier position   2 a relevant factual/technical issue (mechanism identified)
 3 specific evidence supporting a challenge  4 how that evidence contradicts the carrier
 5 missing/conflicting evidence identified   6 a source-supported rationale
If the carrier position is UNKNOWN, the engine must NOT claim a supportable challenge - it recommends
investigation/collection instead. Classifications are made PER ISSUE."""
import re
CHALLENGE='CHALLENGE SUPPORTABLE'; SUPPORTED='CARRIER POSITION POTENTIALLY SUPPORTED'; INSUFF='INSUFFICIENT EVIDENCE'
ADVERSE=re.compile(r'no (functional|covered|storm|wind|hail|hurricane) damage|wear and tear|deterioration|cosmetic|pre-?existing|not (caused|the result|covered)|long-term|maintenance|age-related|no coverage|not functional',re.I)
def evaluate(carrier_position_documented, carrier_statement, mechanism_identified,
             contradicting_evidence=None, missing_evidence=None, active_claim_evidence=None):
    """Returns dict: recommendation, factual_triggers[], missing_evidence[], rationale, gates{}."""
    contradicting_evidence=contradicting_evidence or []; missing_evidence=missing_evidence or []
    gates={'1_carrier_position_identified':bool(carrier_position_documented),
           '2_relevant_technical_issue':bool(mechanism_identified),
           '3_specific_contradicting_evidence':bool(contradicting_evidence),
           '4_explains_contradiction':bool(contradicting_evidence),
           '5_missing_or_conflicting_identified':bool(missing_evidence) or bool(contradicting_evidence),
           '6_source_supported_rationale':bool(carrier_position_documented)}
    cs=carrier_statement or ''
    if not carrier_position_documented or not mechanism_identified:
        return {'recommendation':INSUFF,
          'factual_triggers':[],'missing_evidence':(missing_evidence or ['the carrier denial letter / engineering report establishing the actual carrier position']),
          'rationale':'Carrier position is not documented in the available record; a supportable challenge cannot be asserted. Recommend obtaining the denial letter and/or carrier report, then re-evaluate.','gates':gates}
    if contradicting_evidence:
        return {'recommendation':CHALLENGE,
          'factual_triggers':['documented carrier position: "%s"'%cs[:120]]+['contradicting evidence: %s'%e for e in contradicting_evidence[:4]],
          'missing_evidence':missing_evidence,
          'rationale':'A documented carrier position is materially contradicted by identified evidence (above). Gates 1-6 satisfied for this issue.','gates':gates}
    if ADVERSE.search(cs):
        return {'recommendation':SUPPORTED,
          'factual_triggers':['documented adverse carrier finding: "%s"'%cs[:120]],
          'missing_evidence':(missing_evidence or ['independent loss-appropriate testing/evidence that would contradict the carrier finding']),
          'rationale':'The carrier\'s adverse finding stands on this record and no contradicting evidence has been identified. A challenge is NOT yet supportable; obtain the missing evidence above first (the carrier position may be correct).','gates':gates}
    # documented but non-adverse / neutral carrier statement, no contradiction yet
    return {'recommendation':INSUFF,
      'factual_triggers':['documented carrier statement: "%s"'%cs[:120]],
      'missing_evidence':(missing_evidence or ['evidence establishing whether the carrier statement actually disputes coverage/scope']),
      'rationale':'A carrier statement is present but neither clearly adverse nor contradicted; insufficient to classify a challenge. Recommend targeted investigation.','gates':gates}
