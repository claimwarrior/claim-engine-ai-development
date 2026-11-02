"""Fail-closed, issue-specific evidence gate. Legacy strings remain unverified assertions."""
CHALLENGE = 'CHALLENGE SUPPORTABLE'
SUPPORTED = 'CARRIER POSITION POTENTIALLY SUPPORTED'
INSUFF = 'INSUFFICIENT EVIDENCE'


def cited(record):
    return (isinstance(record, dict) and bool(record.get('source_document'))
            and isinstance(record.get('source_page'), int)
            and not isinstance(record.get('source_page'), bool)
            and record['source_page'] > 0 and bool(record.get('statement')))


def evaluate(carrier_position_documented, carrier_statement, mechanism_identified,
             contradicting_evidence=None, missing_evidence=None, active_claim_evidence=None,
             *, issue_mechanism=None, carrier_source=None, conflict_review=None,
             source_rationale=None, supporting_evidence=None):
    """Structured citations and explicit issue/contradiction review required for a recommendation.

    Callers must validate source authenticity and claim authorization. A source pointer is not
    proof of its contents. Historical facts cannot establish active-claim evidence.
    """
    missing = list(missing_evidence or [])
    source_ok = (bool(carrier_position_documented) and cited(carrier_source)
                 and carrier_source.get('statement') == carrier_statement
                 and carrier_source.get('mechanism') == issue_mechanism
                 and carrier_source.get('source_category') == 'ACTIVE')
    def valid(e, relation):
        return (cited(e) and e.get('mechanism') == issue_mechanism
                and e.get('source_category') == 'ACTIVE'
                and e.get('relationship') == relation
                and bool(e.get('relevance_explanation'))
                and bool(e.get('contradiction_explanation') if relation == 'CONTRADICTS' else e.get('support_explanation'))
                and e.get('reviewed_by')
                and e.get('carrier_source_document') == (carrier_source or {}).get('source_document')
                and e.get('carrier_source_page') == (carrier_source or {}).get('source_page')
                and e.get('carrier_statement') == carrier_statement
                and e in (active_claim_evidence or []))
    contra = [e for e in (contradicting_evidence or []) if valid(e, 'CONTRADICTS')]
    supports = [e for e in (supporting_evidence or []) if valid(e, 'SUPPORTS')]
    rationale_ok = (cited(source_rationale) and source_rationale.get('mechanism') == issue_mechanism
                    and any(source_rationale.get('source_document') == e['source_document']
                            and source_rationale.get('source_page') == e['source_page'] for e in contra+supports))
    gates = {
        '1_carrier_position_identified': bool(source_ok),
        '2_relevant_technical_issue': bool(mechanism_identified and issue_mechanism and issue_mechanism != 'other_losses'),
        '3_specific_contradicting_evidence': bool(contra),
        '4_explains_contradiction': bool(contra),
        '5_missing_or_conflicting_identified': bool(isinstance(conflict_review, dict)
            and conflict_review.get('completed') is True and conflict_review.get('reviewed_by')
            and conflict_review.get('mechanism') == issue_mechanism
            and isinstance(conflict_review.get('missing'), list)
            and isinstance(conflict_review.get('conflicting'), list)),
        '6_source_supported_rationale': bool(rationale_ok),
    }
    recommendation = INSUFF
    if all(gates.values()):
        recommendation = CHALLENGE
    elif (source_ok and gates['2_relevant_technical_issue'] and supports and not contra
          and gates['5_missing_or_conflicting_identified'] and rationale_ok):
        recommendation = SUPPORTED
    if not source_ok:
        missing.append('source-cited carrier position for this issue; user assertions are unverified')
    if not contra:
        missing.append('issue-relevant, cited evidence and reviewed explanation of material contradiction')
    return {'recommendation': recommendation, 'gates': gates,
            'accepted_contradictions':contra if source_ok and gates['2_relevant_technical_issue'] else [],
            'accepted_support':supports if source_ok and gates['2_relevant_technical_issue'] else [],
            'factual_triggers': ([e['statement'] for e in contra]
                                 if recommendation == CHALLENGE else
                                 [e['statement'] for e in supports] if recommendation == SUPPORTED else []),
            'missing_evidence': missing,
            'rationale': (source_rationale['statement'] if recommendation != INSUFF else
                          'Evidence gates are incomplete; investigate before asserting a challenge or carrier support.')}
