# coverage.py: sign-off coverage under the EXISTING owner rule (FRAMEWORK 8d; ruling 2026-11-24): agreeing a decision
# vouches for the ideas filed under it (its ideas and loose lists, as currently placed) and for the evidence and techniques
# attached to those ideas; an item's own sign-off record wins. The same rule as site/template.html stateOf/decOf, so the
# process and the Atlas agree. Three things are kept apart:
#   direct     the item's own Atlas record: agreed with the current text, agreed with other text (reworded; or applying,
#              when an accepted rewording proposal is being applied), read, or none
#   covered_by the home decision, only while that decision is agreed with its current text (a drifted decision covers nothing)
#   effective  the direct state when there is a record; else agreed when signed in its file (hubs) or covered; else proposed
# Not implementation results: whether a feature meets an idea is its governed_by status in consumption/, a separate thing.
# Not a versioned bundle: whether coverage should bind to what was filed when the owner agreed is an open owner question
# (review/owner-questions.json, scope-of-decision-signoff); this module applies the rule as it stands.
# Consumers. Effective coverage: lint's feature-governance check (lint.py, governed_by) and the Atlas state (parity tested).
# Direct signature only, on purpose (exact signed text, not coverage): lint's signed-text protection and theme citation,
# propose.py (a rewording proposal is needed only for directly signed text), consolidate.signed / consolidate_plan (do not
# merge a signed idea), and build.py's signed counts and evidence-after-signature flags. Whether covered children get the
# same text protection is owner question scope-of-decision-signoff; nothing here extends it.
#   ./sb coverage SLUG ...     print the three notions for each item (idea, evidence, technique, decision:<theme>/<n>)
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from store import *


def decision_statement(x, sections_of):
    """The signed text of a decision, as the Atlas build forms it: principle, Default / Why / Changes when, check."""
    main, _open, _hist = sections_of(x)
    pr, ck = x.get('principle') or '', x.get('check') or ''
    return '\n'.join(t for t in (pr, main, ('**Check:** ' + ck) if ck else '') if t)


class Coverage:
    def __init__(self, ag=None, decisions=None, items=None, proposals=None, decided=None):
        """ag: the sign-off cache ({key: {state, statement}}); decisions: {id: {statement, ideas, loose}}; items: {slug:
        {kind: idea|evidence|technique, statement, attached_to: [idea slugs], signed: bool}}; proposals: rewording
        proposals (review/rewording-proposals.jsonl); decided: the owner's proposal decisions (review/proposal-decisions.json).
        Missing arguments are read from the store."""
        if ag is None: ag = agreed()
        if decisions is None:
            import decisions as dc
            decisions = {i: {'statement': decision_statement(x, dc.sections_of), 'ideas': x.get('ideas') or [], 'loose': x.get('loose') or []}
                         for i, x in dc.load().items()}
        if items is None:
            items = {s: {'kind': 'idea', 'statement': d.statement, 'attached_to': [], 'signed': False} for s, d in ideas().items()}
            for s, d in evidence().items():
                items[s] = {'kind': 'technique' if d.fm.get('kind') == 'technique' else 'evidence', 'statement': d.statement,
                            'attached_to': [a.get('to') for a in d.fm.get('attached_to') or [] if a.get('to')], 'signed': False}
        if proposals is None:
            pf = P('review', 'rewording-proposals.jsonl')
            proposals = [json.loads(l) for l in open(pf) if l.strip()] if os.path.exists(pf) else []
        if decided is None:
            df = P('review', 'proposal-decisions.json')
            decided = json.load(open(df)) if os.path.exists(df) else {}
        self.ag, self.decisions, self.items, self.proposals, self.decided = ag, decisions, items, proposals, decided
        self.home = {}
        for i, d in decisions.items():
            for s in list(d.get('ideas') or []) + list(d.get('loose') or []): self.home[s] = i

    def direct(self, key, statement, slug=None):
        """The item's own record: None, or {state, text_matches, applying}."""
        s = self.ag.get(key)
        if not s: return None
        match = s.get('statement') == statement
        # only a proposal the Atlas can see counts: its concept is a live idea and its 'before' is that idea's current text
        # (build.py keeps exactly these); a proposal filed for a former idea never makes a demoted item agreed
        eligible = slug is not None and (self.items.get(slug) or {}).get('kind') == 'idea'
        applying = (eligible and s.get('state') == 'agreed' and not match and any(
            p.get('concept') == slug and (self.decided.get(p['id']) or self.decided.get(p['id'].replace('@', '__')) or {}).get('decision') == 'accepted'
            and p.get('after') == s.get('statement') and p.get('before') == statement for p in self.proposals))
        state = s.get('state') if match or s.get('state') != 'agreed' else ('agreed' if applying else 'reworded')
        return {'state': state, 'text_matches': match, 'applying': applying}

    def decision_state(self, did):
        d = self.decisions.get(did)
        if not d: return None
        r = self.direct('decision:' + did, d['statement'])
        return r['state'] if r else 'proposed'

    def home_decision(self, slug, depth=0):
        it = self.items.get(slug)
        if not it or depth > 3: return None
        if it['kind'] == 'idea': return self.home.get(slug)
        a = (it.get('attached_to') or [None])[0]  # the first attachment, as the Atlas does
        return self.home_decision(a, depth + 1) if a else None

    def of(self, slug):
        """{direct, covered_by, effective} for an idea, evidence or technique slug, or decision:<theme>/<n>."""
        if slug.startswith('decision:'):
            did = slug[len('decision:'):]; d = self.decisions.get(did)
            if not d: return {'item': slug, 'error': 'no such decision'}
            r = self.direct(slug, d['statement'])
            return {'item': slug, 'direct': r, 'covered_by': None, 'effective': r['state'] if r else 'proposed'}
        it = self.items.get(slug)
        if not it: return {'item': slug, 'error': 'no such live item'}
        r = self.direct(slug, it['statement'], slug)
        h = self.home_decision(slug)
        cov = h if h and self.decision_state(h) == 'agreed' else None
        eff = r['state'] if r else 'agreed' if it.get('signed') or cov else 'proposed'
        return {'item': slug, 'kind': it['kind'], 'direct': r, 'home_decision': h, 'covered_by': None if r else cov,
                'decision_agreed_but_overridden': bool(r and cov), 'effective': eff}


if __name__ == '__main__':
    c = Coverage()
    for s in sys.argv[1:] or []: print(json.dumps(c.of(s), ensure_ascii=False))
