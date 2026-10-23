# -*- coding: utf-8 -*-
"""Phase 4 - in-memory issue index (TF-IDF, pure python + math). Indexes the issue-level records so
retrieval can match on the actual disputed issue, not the whole case. Reused by hybrid_retrieval."""
import os, re, json, math, collections
TOK=re.compile(r'[a-z0-9]+')
class IssueIndex:
    def __init__(self, issues_path, extra=None):
        with open(issues_path,encoding='utf-8') as f:
            self.issues=[json.loads(l) for l in f if l.strip()]
        self.issues += list(extra or [])
        if len({i['issue_id'] for i in self.issues}) != len(self.issues):
            raise ValueError('duplicate issue IDs in retrieval index')
        self.docs=[self._text(i) for i in self.issues]
        self.toks=[TOK.findall(d) for d in self.docs]; self.N=len(self.docs) or 1
        df=collections.Counter()
        for t in self.toks:
            for w in set(t): df[w]+=1
        self.idf={w:math.log((self.N+1)/(c+1))+1 for w,c in df.items()}
        self.dvecs=[self._vec(t) for t in self.toks]
    def _text(self,i):
        cp=i.get('carrier_position') or {}
        return ' '.join([i.get('damage_mechanism') or '', i.get('disputed_building_component') or '',
          ' '.join(i.get('subtype') or []), cp.get('statement') or '', ' '.join(i.get('investigation_methods') or []),
          ' '.join(i.get('estimate_scope_terms') or []), i.get('issue_kind') or '']).lower()
    def _vec(self,toks):
        tf=collections.Counter(toks); v={w:(c/len(toks))*self.idf.get(w,math.log(self.N+1)+1) for w,c in tf.items()} if toks else {}
        nrm=math.sqrt(sum(x*x for x in v.values())) or 1.0
        return {w:x/nrm for w,x in v.items()}
    def qvec(self,q): return self._vec(TOK.findall(q.lower()))
    def sim(self,qv,i): return sum(qv.get(w,0)*x for w,x in self.dvecs[i].items())
