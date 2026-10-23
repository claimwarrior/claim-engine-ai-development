# -*- coding: utf-8 -*-
"""Part 6 - run the 5 required claim scenarios through the ACTUAL retrieval prototype and produce
FIVE_CLAIM_INTELLIGENCE_DEMONSTRATIONS.md. For each: the query, retrieved records, historical cases, exact
source citations, what the AI can/cannot conclude, additional evidence, next actions, expert/attorney
questions, and an attorney-referral checklist. Honest where historical support is thin; no fabricated cases."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import retrieve
OUTDIR=sys.argv[1]
SCEN=[
 ('Scenario 1 - Water','A carrier denies a pipe leak claim citing long-term seepage and deterioration.',
  'pipe leak long-term seepage deterioration denial sudden accidental discharge','water_plumbing',None),
 ('Scenario 2 - Roof','A carrier attributes roof damage to wear and tear rather than hail.',
  'roof hail damage vs wear and tear aging functional damage denial','roof_wind_hail','wear_and_tear'),
 ('Scenario 3 - Fire','A carrier pays visible fire damage but disputes smoke contamination in adjacent rooms.',
  'fire smoke soot contamination adjacent rooms HVAC dispute','fire_smoke',None),
 ('Scenario 4 - Structural','A carrier denies foundation/framing damage based on pre-existing settlement.',
  'foundation framing damage pre-existing settlement structural movement','structural_foundation',None),
 ('Scenario 5 - Commercial','A carrier disputes business interruption and restoration scope after a covered loss.',
  'commercial business interruption period of restoration scope dispute income','commercial_bi',None),
]
L=['# Five Claim-Intelligence Demonstrations','',
 '*Produced by running the actual local retrieval prototype (`code/retrieve.py`) over the 359-record knowledge base. SOURCE-CONFIRMED evidence (attributed carrier conclusions with file+page, estimate scope, documented outcomes) is kept separate from RESEARCHER-DERIVED guidance (the loss-type x denial-ground framework + national standards). Where historical support is thin, it says so. No fabricated cases or citations.*','']
for name,desc,q,lt,gr in SCEN:
    res=retrieve.search(q, loss_type=lt, ground=gr, top=4)
    L.append('## %s'%name); L.append('**Claim problem:** %s'%desc); L.append('')
    L.append('**1. Query to the knowledge base:** `%s` (filters: loss_type=%s%s)'%(q,lt,', ground='+gr if gr else ''))
    L.append('')
    genuine=[r for _,sim,r in res if r['carrier_position_intelligence']['has_genuine_carrier_conclusion']]
    L.append('**2-4. Retrieved intelligence records / historical cases / source citations:**')
    if not res:
        L.append('- _No records matched. Insufficient historical support for this exact problem in the current corpus._')
    for _,sim,r in res:
        cp=r['carrier_position_intelligence']
        cite=', '.join('%s p%s'%(c.get('file'),c.get('page')) for c in (r['source_documents'] or [])[:2]) or 'n/a'
        concl=cp['documented_rationale'] if cp['has_genuine_carrier_conclusion'] else 'NOT_EXTRACTED (no genuine carrier conclusion in this exhibit)'
        L.append('- **%s** (%s, %s, quality %d, rel %.2f) — carrier conclusion: _%s_ — cites: %s — outcome: %s'%(
          r['intelligence_id'], r['source_case_ids'][0].split('_')[0], r['jurisdiction'].get('state') or '?',
          r.get('evidence_quality_score',0), sim, (concl[:150]), cite, r['litigation_strategy_intelligence'].get('documented_outcome')))
    L.append('')
    # what can / cannot conclude
    L.append('**5. What the AI can conclude:** %s'%(
      'At least one retrieved case has a SOURCE-CONFIRMED carrier/engineer conclusion on this loss type; the loss-appropriate investigation set and playbook apply.' if genuine
      else 'Only loss-appropriate investigation guidance and comparable-case patterns — NO source-confirmed carrier conclusion was retrieved for this exact problem.'))
    L.append('**6. What the AI cannot conclude:** it cannot state the active claim\'s outcome, the carrier\'s exact denial language (unless in the active file), or any state-law answer (VERIFY only). It cannot treat keyword-detected denial grounds as a proven carrier position.')
    # researcher-derived investigation (from top record)
    inv=(res[0][2]['investigation_intelligence']['recommended_investigations'] if res else [])
    L.append('**7. Additional evidence to obtain (loss-appropriate, researcher-derived):** %s'%('; '.join(inv[:6]) or 'independent inspection + scope documentation'))
    L.append('**8. Recommended next actions:** %s'%(res[0][2].get('recommendation_tier') if res else 'INSUFFICIENT EVIDENCE')+' — gather the evidence above, then re-evaluate; route coverage/exclusion issues to attorney.')
    L.append('**9. Questions for engineer / estimator / attorney:** Did the carrier\'s expert perform loss-appropriate testing and document it? Is there an independent estimate to compare scope? Which state\'s law governs the asserted ground(s)? (VERIFY)')
    L.append('**10. Attorney-referral checklist:** policy + endorsements index; the denial letter; the carrier/engineer report; independent report + estimate; photo set with captions; claim chronology; the specific state-law questions above (VERIFY); exhibit index. Items from the ACTIVE claim are [ACTIVE] fill-ins, not supplied by this KB.')
    L.append('')
open(os.path.join(OUTDIR,'FIVE_CLAIM_INTELLIGENCE_DEMONSTRATIONS.md'),'w',encoding='utf-8').write('\n'.join(L))
print('DEMOS written | scenarios',len(SCEN))
