# -*- coding: utf-8 -*-
"""Phase 0 (item 0-2) — extraction evaluation harness. Pure-Python scorer (no external deps, no paid
APIs). Scores a set of {passage, predicted_label, gold_label} rows into per-type precision/recall/F1,
a confusion matrix, and the critical allegation-vs-finding confusion rate. The SAME harness scores:
(a) the regex baseline vs SME-validated gold labels, (b) a future LLM-assisted extraction vs the same
gold, (c) a hybrid. Ground-truth gold labels come from SME review (see goldset worksheet); AI-bootstrap
labels are accepted only as provisional and clearly flagged. Nothing here runs a model or mutates data."""
import collections
def score(rows, label_key_pred='predicted_label', label_key_gold='gold_label'):
    """rows: list of dicts each with a predicted and a gold label. Returns metrics dict."""
    rows=[r for r in rows if r.get(label_key_gold)]  # only scored where gold exists
    labels=sorted({r[label_key_gold] for r in rows} | {r[label_key_pred] for r in rows})
    tp=collections.Counter(); fp=collections.Counter(); fn=collections.Counter()
    confusion=collections.Counter()
    for r in rows:
        g=r[label_key_gold]; p=r[label_key_pred]
        confusion[(g,p)]+=1
        if p==g: tp[g]+=1
        else: fp[p]+=1; fn[g]+=1
    per={}
    for lab in labels:
        prec=tp[lab]/(tp[lab]+fp[lab]) if (tp[lab]+fp[lab]) else None
        rec=tp[lab]/(tp[lab]+fn[lab]) if (tp[lab]+fn[lab]) else None
        f1=(2*prec*rec/(prec+rec)) if (prec and rec) else None
        per[lab]={'tp':tp[lab],'fp':fp[lab],'fn':fn[lab],
                  'precision':round(prec,3) if prec is not None else None,
                  'recall':round(rec,3) if rec is not None else None,
                  'f1':round(f1,3) if f1 is not None else None}
    n=len(rows); correct=sum(tp.values())
    # honesty-critical confusions
    alleg_as_finding=confusion[('POLICYHOLDER_ALLEGATION','COURT_FINDING')]
    finding_as_alleg=confusion[('COURT_FINDING','POLICYHOLDER_ALLEGATION')]
    policy_as_carrier=confusion[('POLICY_LANGUAGE','CARRIER_STATEMENT')]
    return {'scored_rows':n,'overall_accuracy':round(correct/n,3) if n else None,
            'macro_f1':round(sum(v['f1'] for v in per.values() if v['f1'] is not None)/max(1,sum(1 for v in per.values() if v['f1'] is not None)),3),
            'per_label':per,
            'honesty_critical_confusions':{'allegation_classified_as_court_finding':alleg_as_finding,
                'court_finding_classified_as_allegation':finding_as_alleg,'policy_language_as_carrier':policy_as_carrier},
            'confusion_pairs':{f'{g}->{p}':c for (g,p),c in confusion.most_common() if g!=p}}
def citation_accuracy(rows, page_key_pred='pred_page', page_key_gold='gold_page'):
    rows=[r for r in rows if r.get(page_key_gold)]
    if not rows: return None
    ok=sum(1 for r in rows if r.get(page_key_pred)==r.get(page_key_gold))
    return round(ok/len(rows),3)
if __name__=='__main__':
    # tiny self-test
    demo=[{'predicted_label':'CARRIER_STATEMENT','gold_label':'CARRIER_STATEMENT'},
          {'predicted_label':'COURT_FINDING','gold_label':'POLICYHOLDER_ALLEGATION'}]
    import json; print(json.dumps(score(demo),indent=2))
