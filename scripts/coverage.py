# coverage.py: sign-off coverage under the owner's rules, shared by the process (lint governance) and the Atlas (parity
# tested). Owner answer scope-of-decision-signoff = b (2026-11-25; review/specs/c1-decision-signoff-bundle.md): agreeing a
# decision covers what was filed under it when the owner agreed, recorded as a bundle in the agreement record. Kept apart:
#   direct      the item's own Atlas record: agreed with the current text, agreed with other text (reworded), read, or
#               agreed with older text whose rewording the owner accepted in an answer (review/answer-applications.json)
#   covered_by  the home decision, only while that decision is agreed with its current text AND its bundle (v1, matching
#               decision rev and fingerprint) holds this item with the same full-content rev and the same placement (via)
#   assessed    an item added or changed since agreement that a passing audit judged correct and fitting the decision
#               (review/assessed-additions.jsonl), bound to that exact agreement event (bundle_at, bundle_fp); this is
#               never the owner's signature and is never written to the owner's records
#   effective   agreed | assessed_since_agreed | added_since_agreed | changed_since_agreed | read | reworded | proposed
# A decision agreed without a valid bundle covers nothing (never dynamic coverage). Text drift covers nothing.
# Consumers. Effective state: lint's feature-governance check (agreed and assessed_since_agreed are eligible) and the Atlas.
# Direct signature only, on purpose: lint's signed-text protection, propose.py, consolidate.signed / consolidate_plan,
# build.py's signed counts and evidence-after-signature flags.
#   ./sb coverage SLUG ...     print the notions for each item (idea, evidence, technique, decision:<theme>/<n>)
import json, os, sys, hashlib, re
sys.path.insert(0, os.path.dirname(__file__))
from store import *

BUNDLE_V = 1
EFFECTIVE_ELIGIBLE = ('agreed', 'assessed_since_agreed')  # what lint feature governance accepts


def h16(text): return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]
def item_rev(text): return h16(text)  # the whole item file: statement, sources, limits, attachments, history
def canonical(obj): return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
def bundle_fp(bundle):
    """Fingerprint of a bundle's content (its own 'fp' field excluded), the same canonical form the Atlas hashes."""
    return h16(canonical({k: v for k, v in bundle.items() if k != 'fp'}))


def decision_statement(x, sections_of):
    """The signed text of a decision, as the Atlas build forms it: principle, Default / Why / Changes when, check."""
    main, _open, _hist = sections_of(x)
    pr, ck = x.get('principle') or '', x.get('check') or ''
    return '\n'.join(t for t in (pr, main, ('**Check:** ' + ck) if ck else '') if t)


def ledger_latest():
    f = P('review', 'owner-answers.jsonl'); last = {}
    for l in (open(f) if os.path.exists(f) else []):
        if l.strip(): e = json.loads(l); last[e['id']] = e
    return last


def load_applications():
    f = P('review', 'answer-applications.json')
    return json.load(open(f)).get('applications', []) if os.path.exists(f) else []


def application_valid(e, ev, proposals):
    """The one predicate (the Atlas applies the same one to the live q:<id> document): the latest answer event for the
    question still has the frozen answer, answer time and option wording, and the proposal still exists with the frozen id, before and
    after. ev: {event, answer, option} from the ledger (backend) or the live record (Atlas, event 'answered' if present)."""
    if not ev or ev.get('event') not in ('answered', 'changed') or ev.get('answer') != e.get('answer') or ev.get('option') != e.get('option') \
       or ev.get('at') != e.get('answer_at'): return False  # the exact answer event: a changed or re-given answer has a new time
    return proposal_frozen(e, proposals)


def proposal_frozen(e, proposals):
    """The proposal still exists with exactly the frozen id, concept, before and after."""
    return any(p.get('id') == e.get('proposal') and p.get('concept') == e.get('concept') and p.get('before') == e.get('before') and p.get('after') == e.get('after') for p in proposals)


def answer_acceptances(entries=None, ledger=None, proposals=None):
    """{concept: entry} for rewordings the owner accepted in a question answer, valid per application_valid."""
    if entries is None: entries = load_applications()
    if ledger is None: ledger = ledger_latest()
    if proposals is None:
        pf = P('review', 'rewording-proposals.jsonl'); proposals = [json.loads(l) for l in open(pf) if l.strip()] if os.path.exists(pf) else []
    return {e['concept']: e for e in entries if application_valid(e, ledger.get(e.get('question')), proposals)}


HEX16, HEX40, ISO = re.compile(r'[0-9a-f]{16}'), re.compile(r'[0-9a-f]{40}'), re.compile(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?Z')
KINDS = ('idea', 'evidence', 'technique')


def bundle_problem(b, rec):
    """None when bundle b (in agreement record rec) is a complete, well-formed v1 bundle; else why. Fails closed on any
    missing or malformed field: the agreement event time, the build commit, the build date, the decision rev, the items
    (each {id, kind, rev, via}, ids unique, ideas via idea|loose, others via an idea in the bundle) and the fingerprint."""
    if not isinstance(b, dict): return 'agreed without a recorded bundle'
    if type(b.get('v')) is not int or b['v'] != BUNDLE_V: return f'unknown bundle version {b.get("v")!r}'  # an int 1, never True
    if not isinstance(rec.get('at'), str) or not ISO.fullmatch(rec['at']): return 'agreement record has no valid time (at)'
    if not isinstance(b.get('build'), str) or not HEX40.fullmatch(b['build']): return 'bundle has no valid build commit'
    if not isinstance(b.get('built'), str) or not re.fullmatch(r'\d{4}-\d\d-\d\d', b['built']): return 'bundle has no valid build date'
    if not isinstance(b.get('decision_rev'), str) or not HEX16.fullmatch(b['decision_rev']): return 'bundle has no valid decision_rev'
    its = b.get('items')
    if not isinstance(its, list): return 'bundle has no item list'  # an empty list is valid: the decision had nothing filed
    if not all(isinstance(e, dict) and set(e) == {'id', 'kind', 'rev', 'via'} and all(isinstance(e[k], str) and e[k] for k in e)
               and e['kind'] in KINDS and HEX16.fullmatch(e['rev']) for e in its): return 'bundle has a malformed item'
    ids = [e['id'] for e in its]
    if len(set(ids)) != len(ids): return 'bundle lists an item twice'
    ideas_in = {e['id'] for e in its if e['kind'] == 'idea'}
    if any((e['via'] not in ('idea', 'loose')) if e['kind'] == 'idea' else (e['via'] not in ideas_in) for e in its): return 'bundle has an inconsistent placement'
    if not isinstance(b.get('fp'), str) or b['fp'] != bundle_fp(b): return 'bundle fingerprint missing or mismatched'
    return None


def accepted_rewordings_now(cov=None):
    """{concept: (after text, answer time)} for answer-accepted rewordings that the shared predicate accepts now
    (coverage.direct accepted_in_answer: frozen proposal, exact answer event, owner record older than the answer). The
    signals anomaly check uses this, so it, lint and the Atlas agree."""
    if cov is None:
        acc = answer_acceptances()
        if not acc: return {}
        cov = Coverage(acceptances=acc)
    out = {}
    for slug, e in cov.acceptances.items():
        it = cov.items.get(slug)
        if it and (cov.direct(slug, it['statement'], slug) or {}).get('accepted_in_answer'): out[slug] = (e['after'], e['answer_at'])
    return out


class Coverage:
    def __init__(self, ag=None, decisions=None, items=None, proposals=None, decided=None, receipts=None, acceptances=None):
        """ag: sign-off cache {key: {state, statement, at, bundle?}}; decisions: {id: {statement, ideas, loose, rev?}};
        items: {slug: {kind, statement, attached_to, rev?, signed?}}; proposals, decided: rewording proposals and the
        owner's proposal decisions; receipts: assessed additions; acceptances: {concept: answer acceptance}. Missing
        arguments are read from the store."""
        if ag is None: ag = agreed()
        if decisions is None:
            import decisions as dc
            decisions = {i: {'statement': decision_statement(x, dc.sections_of), 'ideas': x.get('ideas') or [], 'loose': x.get('loose') or []}
                         for i, x in dc.load().items()}
        for d in decisions.values(): d.setdefault('rev', h16(d['statement']))
        if items is None:
            items = {s: {'kind': 'idea', 'statement': d.statement, 'attached_to': [], 'signed': False, 'rev': item_rev(d.text)} for s, d in ideas().items()}
            for s, d in evidence().items():
                items[s] = {'kind': 'technique' if d.fm.get('kind') == 'technique' else 'evidence', 'statement': d.statement,
                            'attached_to': [a.get('to') for a in d.fm.get('attached_to') or [] if a.get('to')], 'signed': False, 'rev': item_rev(d.text)}
        if proposals is None:
            pf = P('review', 'rewording-proposals.jsonl')
            proposals = [json.loads(l) for l in open(pf) if l.strip()] if os.path.exists(pf) else []
        if decided is None:
            df = P('review', 'proposal-decisions.json')
            decided = json.load(open(df)) if os.path.exists(df) else {}
        if receipts is None:
            rf = P('review', 'assessed-additions.jsonl')
            receipts = [json.loads(l) for l in open(rf) if l.strip()] if os.path.exists(rf) else []
        if acceptances is None: acceptances = answer_acceptances(proposals=proposals)
        self.ag, self.decisions, self.items, self.proposals, self.decided = ag, decisions, items, proposals, decided
        self.receipts, self.acceptances = receipts, acceptances
        self.home, self.via = {}, {}
        for i, d in decisions.items():
            for k, lst in (('idea', d.get('ideas') or []), ('loose', d.get('loose') or [])):
                for s in lst: self.home[s] = i; self.via[s] = k

    def direct(self, key, statement, slug=None):
        """The item's own record: None, or {state, text_matches, applying, accepted_in_answer}."""
        s = self.ag.get(key)
        if not s: return None
        match = s.get('statement') == statement
        # only a proposal the Atlas can see counts: its concept is a live idea and its 'before' is that idea's current text
        eligible = slug is not None and (self.items.get(slug) or {}).get('kind') == 'idea'
        applying = (eligible and s.get('state') == 'agreed' and not match and any(
            p.get('concept') == slug and (self.decided.get(p['id']) or self.decided.get(p['id'].replace('@', '__')) or {}).get('decision') == 'accepted'
            and p.get('after') == s.get('statement') and p.get('before') == statement for p in self.proposals))
        acc = self.acceptances.get(slug) if eligible else None
        # the owner's record still holds the old text; the new text was accepted in an answer: agreed, but labelled as such
        # ...and only while no later direct action on the item supersedes the answer (a record newer than the answer wins;
        # a record without a time is not taken as older)
        in_answer = bool(acc and s.get('state') == 'agreed' and not match and s.get('statement') == acc.get('before') and statement == acc.get('after')
                         and isinstance(s.get('at'), str) and isinstance(acc.get('answer_at'), str) and s['at'] < acc['answer_at'])
        state = s.get('state') if match or s.get('state') != 'agreed' else ('agreed' if applying or in_answer else 'reworded')
        return {'state': state, 'text_matches': match, 'applying': applying, 'accepted_in_answer': in_answer}

    def decision_state(self, did):
        d = self.decisions.get(did)
        if not d: return None
        r = self.direct('decision:' + did, d['statement'])
        return r['state'] if r else 'proposed'

    def bundle(self, did):
        """(bundle, None) when decision did is agreed with its current text and holds a valid v1 bundle; else (None, why)."""
        d = self.decisions.get(did); rec = self.ag.get('decision:' + did) or {}
        if self.decision_state(did) != 'agreed': return None, 'decision not agreed with its current text'
        b = rec.get('bundle')
        if not isinstance(b, dict): return None, 'agreed without a recorded bundle'
        why = bundle_problem(b, rec)
        if why: return None, why
        if b['decision_rev'] != d['rev']: return None, 'bundle decision_rev does not match the decision text'
        return b, None

    def home_decision(self, slug, depth=0):
        it = self.items.get(slug)
        if not it or depth > 3: return None
        if it['kind'] == 'idea': return self.home.get(slug)
        a = (it.get('attached_to') or [None])[0]  # the first attachment, as the Atlas does
        return self.home_decision(a, depth + 1) if a else None

    def current_via(self, slug):
        it = self.items.get(slug) or {}
        return self.via.get(slug) if it.get('kind') == 'idea' else (it.get('attached_to') or [None])[0]

    def assessed(self, did, slug, rec, b):
        it = self.items[slug]
        return next((r for r in self.receipts if r.get('decision') == did and r.get('item') == slug and r.get('rev') == it.get('rev')
                     and r.get('via') == self.current_via(slug) and r.get('decision_rev') == self.decisions[did]['rev']
                     and r.get('bundle_at') == rec.get('at') and r.get('bundle_fp') == b.get('fp')), None)

    def of(self, slug):
        """The notions for an idea, evidence or technique slug, or decision:<theme>/<n>."""
        if slug.startswith('decision:'):
            did = slug[len('decision:'):]; d = self.decisions.get(did)
            if not d: return {'item': slug, 'error': 'no such decision'}
            r = self.direct(slug, d['statement']); b, why = self.bundle(did) if r and r['state'] == 'agreed' else (None, None)
            return {'item': slug, 'direct': r, 'covered_by': None, 'effective': r['state'] if r else 'proposed', 'bundle_ok': bool(b), 'bundle_problem': why}
        it = self.items.get(slug)
        if not it: return {'item': slug, 'error': 'no such live item'}
        r = self.direct(slug, it['statement'], slug)
        h = self.home_decision(slug)
        out = {'item': slug, 'kind': it['kind'], 'direct': r, 'home_decision': h, 'covered_by': None, 'assessed_by': None, 'bundle_problem': None,
               'decision_agreed_but_overridden': bool(r and h and self.decision_state(h) == 'agreed')}
        if r: out['effective'] = r['state']; return out
        if it.get('signed'): out['effective'] = 'agreed'; return out
        if not h or self.decision_state(h) != 'agreed': out['effective'] = 'proposed'; return out
        b, why = self.bundle(h)
        if not b: out.update(effective='proposed', bundle_problem=why); return out
        entry = next((e for e in b['items'] if e.get('id') == slug), None)
        if entry and entry.get('kind') == it['kind'] and entry.get('rev') == it.get('rev') and entry.get('via') == self.current_via(slug):
            out.update(effective='agreed', covered_by=h); return out
        rc = self.assessed(h, slug, self.ag['decision:' + h], b)
        if rc: out.update(effective='assessed_since_agreed', assessed_by=rc.get('batch')); return out
        out['effective'] = 'changed_since_agreed' if entry else 'added_since_agreed'
        return out


def make_bundle(cov, did, build, built):
    """The bundle the Atlas records when the owner agrees decision did: every idea filed under it (via idea | loose) and
    every evidence or technique whose first attachment is one of those ideas (via <idea>), with full-content revs.
    Items sorted by id; fp over the canonical form. The Atlas builds the same list from the served page (parity tested)."""
    d = cov.decisions[did]; ids = [(s, 'idea') for s in d.get('ideas') or []] + [(s, 'loose') for s in d.get('loose') or []]
    items = [{'id': s, 'kind': 'idea', 'rev': cov.items[s]['rev'], 'via': v} for s, v in ids if s in cov.items]
    filed = {s for s, _ in ids}
    items += [{'id': s, 'kind': it['kind'], 'rev': it['rev'], 'via': it['attached_to'][0]} for s, it in cov.items.items()
              if it['kind'] != 'idea' and it.get('attached_to') and it['attached_to'][0] in filed]
    b = {'v': BUNDLE_V, 'build': build, 'built': built, 'decision_rev': d['rev'], 'items': sorted(items, key=lambda x: x['id'])}
    b['fp'] = bundle_fp(b); return b


def receipts_for(cov, batch, touched, evidence_sets, audit_commit, audit_at, blocked=()):
    """Assessed-addition receipts a fully passing audit of batch may record.
    touched: [(stage, key, slug)]: 'ingest' keys are the log lines of the batch that created or changed slug (judged at the
      review target); 'final' keys are change:<path> obligations of the repair (judged at the final target).
    evidence_sets: {stage: {'snapshot', 'judged': {slug: {rev, decision, decision_rev, via} at that snapshot},
      'runs': {run: [rows, each with 'key']}, 'key_ok': {key: bool}, 'min_runs'}}; ingest key_ok = merged verdict 'correct',
      final key_ok = that obligation 'resolved'.
    blocked: slugs an original judgment left unclear (or otherwise unsettled): never promoted, whatever a repair did.
    An item qualifies only if it is added or changed since agreement in an agreed decision with a valid bundle, the set's
    judged context equals the current one (rev, home decision, decision rev, placement), key_ok, at least min_runs runs,
    and EVERY run's row for that key says fit {decision, item, verdict: fits, scope_unchanged: true} at that snapshot.
    A final 'resolved' alone is not a fit judgment. Unclear or missing fit qualifies nothing."""
    out, done = [], set()
    for stage, key, slug in touched:
        if slug in blocked or slug in done: continue
        st = cov.of(slug)
        if st.get('effective') not in ('added_since_agreed', 'changed_since_agreed'): continue
        did = st['home_decision']; b, _ = cov.bundle(did)
        es = evidence_sets.get(stage)
        if not b or not es: continue
        it = cov.items[slug]; runs = es.get('runs') or {}
        if (es.get('judged') or {}).get(slug) != {'rev': it['rev'], 'decision': did, 'decision_rev': cov.decisions[did]['rev'], 'via': cov.current_via(slug)}: continue
        if not es.get('key_ok', {}).get(key) or len(runs) < es.get('min_runs', 2): continue
        if all(any(r.get('key') == key and r.get('snapshot') == es['snapshot'] and isinstance(r.get('fit'), dict)
                   and r['fit'].get('decision') == did and r['fit'].get('item') == slug and r['fit'].get('verdict') == 'fits'
                   and r['fit'].get('scope_unchanged') is True for r in rows) for rows in runs.values()):
            rec = cov.ag['decision:' + did]; done.add(slug)
            out.append({'decision': did, 'decision_rev': cov.decisions[did]['rev'], 'bundle_at': rec.get('at'), 'bundle_fp': b['fp'],
                        'item': slug, 'kind': it['kind'], 'rev': it['rev'], 'via': cov.current_via(slug), 'batch': batch, 'stage': stage,
                        'key': key, 'snapshot': es['snapshot'], 'audit_commit': audit_commit, 'audit_at': audit_at})
    return out


def any_valid_bundle(cov):
    return any(cov.bundle(d)[0] is not None for d in cov.decisions if (cov.ag.get('decision:' + d) or {}).get('state') == 'agreed')


def judged_context(cov, slugs):
    """{slug: {rev, decision, decision_rev, via}} as the store at hand holds them (run with SB_ROOT at a snapshot)."""
    out = {}
    for s in slugs:
        if s not in cov.items: continue
        did = cov.home_decision(s)
        out[s] = {'rev': cov.items[s]['rev'], 'decision': did, 'decision_rev': cov.decisions[did]['rev'] if did else None, 'via': cov.current_via(s)}
    return out


if __name__ == '__main__':
    if sys.argv[1:2] == ['--judged']:  # used by the audit on a materialized snapshot
        print(json.dumps(judged_context(Coverage(ag={}, receipts=[], acceptances={}), sys.argv[2:]))); sys.exit(0)
    c = Coverage()
    for s in sys.argv[1:] or []: print(json.dumps(c.of(s), ensure_ascii=False))
