# -*- coding: utf-8 -*-
"""Phase 3 - provider-neutral LLM adapter with a DETERMINISTIC FALLBACK.
Detects an available provider (Anthropic or OpenAI) from environment credentials + installed SDK. If one is
available it is used for semantic interpretation/reasoning; otherwise a deterministic fallback runs and the
caller is told, explicitly, that NO actual LLM was invoked. The fallback performs structured, rule-based
synthesis over retrieved evidence - it is NOT presented as equivalent to LLM reasoning.

Honesty: callers must surface adapter.provider ('anthropic'|'openai'|'deterministic_fallback') and
adapter.llm_invoked (bool) in any output."""
import os
class LLMAdapter:
    def __init__(self):
        self.provider='deterministic_fallback'; self.model=None; self._client=None; self.llm_invoked=False
        ak=os.environ.get('ANTHROPIC_API_KEY') or os.environ.get('CLAUDE_API_KEY')
        ok=os.environ.get('OPENAI_API_KEY')
        if ak:
            try:
                import anthropic
                self._client=anthropic.Anthropic(api_key=ak); self.provider='anthropic'; self.model='claude-opus-5-5'
            except Exception: pass
        if self.provider=='deterministic_fallback' and ok:
            try:
                import openai
                self._client=openai.OpenAI(api_key=ok); self.provider='openai'; self.model='gpt-4o'
            except Exception: pass
    @property
    def available(self): return self.provider!='deterministic_fallback'
    def complete(self, system, prompt, max_tokens=1200):
        """Return (text, used_llm). On fallback returns (None, False) so the caller runs deterministic logic."""
        if self.provider=='anthropic':
            try:
                m=self._client.messages.create(model=self.model,max_tokens=max_tokens,system=system,
                    messages=[{'role':'user','content':prompt}])
                self.llm_invoked=True; return (''.join(b.text for b in m.content if getattr(b,'type','')=='text'), True)
            except Exception as e: return (None, False)
        if self.provider=='openai':
            try:
                r=self._client.chat.completions.create(model=self.model,max_tokens=max_tokens,
                    messages=[{'role':'system','content':system},{'role':'user','content':prompt}])
                self.llm_invoked=True; return (r.choices[0].message.content, True)
            except Exception as e: return (None, False)
        return (None, False)
_ADAPTER=None
def get_adapter():
    global _ADAPTER
    if _ADAPTER is None: _ADAPTER=LLMAdapter()
    return _ADAPTER
if __name__=='__main__':
    a=get_adapter()
    print('provider:',a.provider,'| available(real LLM):',a.available)
    print('NOTE: with no credentials this is the deterministic fallback - structured synthesis, NOT LLM semantic reasoning.')
