# test_coverage.py: sign-off coverage (scripts/coverage.py) on injected data, so no live sign-off is created.
# Owner answer scope-of-decision-signoff = b: an agreed decision covers what its bundle recorded at agreement (full-content
# item revs and placement); additions and changes read added/changed since agreed until a matching assessed-addition
# receipt (bound to that agreement event) exists. Also: direct records, overrides, drift, accepted rewordings (proposal
# card and owner answer), and receipts_for (the audit's promotion rule).
#   uv run --with pyyaml python scripts/tests/test_coverage.py
import os, sys, copy
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from coverage import Coverage, bundle_fp, h16, answer_acceptances, receipts_for, any_valid_bundle, accepted_rewordings_now
D0 = {'mem/2': {'statement': 'Decision text v1', 'ideas': ['idea-a', 'idea-b'], 'loose': ['idea-l']}, 'mem/3': {'statement': 'Other', 'ideas': ['idea-c'], 'loose': []}}
I0 = {'idea-a': {'kind': 'idea', 'statement': 'A says', 'attached_to': [], 'rev': 'a111111111111111'}, 'idea-b': {'kind': 'idea', 'statement': 'B says', 'attached_to': [], 'rev': 'b111111111111111'},
      'idea-l': {'kind': 'idea', 'statement': 'L says', 'attached_to': [], 'rev': 'c111111111111111'}, 'idea-c': {'kind': 'idea', 'statement': 'C says', 'attached_to': [], 'rev': 'd111111111111111'},
      'ev-a': {'kind': 'evidence', 'statement': 'found', 'attached_to': ['idea-a'], 'rev': 'e111111111111111'}, 'tech-c': {'kind': 'technique', 'statement': 'do', 'attached_to': ['idea-c'], 'rev': 'f111111111111111'},
      'idea-x': {'kind': 'idea', 'statement': 'homeless', 'attached_to': [], 'rev': '0111111111111111'}}
AT = '2026-12-01T00:00:00Z'
def bundle(items=None, decision_text='Decision text v1', v=1):
    b = {'v': v, 'build': 'f' * 40, 'built': '2026-12-01', 'decision_rev': h16(decision_text),
         'items': items if items is not None else [{'id': 'idea-a', 'kind': 'idea', 'rev': 'a111111111111111', 'via': 'idea'}, {'id': 'idea-b', 'kind': 'idea', 'rev': 'b111111111111111', 'via': 'idea'},
                                                   {'id': 'idea-l', 'kind': 'idea', 'rev': 'c111111111111111', 'via': 'loose'}, {'id': 'ev-a', 'kind': 'evidence', 'rev': 'e111111111111111', 'via': 'idea-a'}]}
    b['fp'] = bundle_fp(b); return b
def signed(b=None, text='Decision text v1', at=AT): return {'decision:mem/2': {'state': 'agreed', 'statement': text, 'at': at, **({'bundle': b} if b is not None else {})}}
res = []
def check(name, cond, got=None): res.append(bool(cond)); print(('ok   ' if cond else 'FAIL ') + name + ('' if cond or got is None else f'\n     {got}'))
def cv(ag, items=None, decisions=None, **k):
    return Coverage(ag=ag, decisions=copy.deepcopy(decisions or D0), items=copy.deepcopy(items or I0), proposals=k.get('proposals', []), decided=k.get('decided', {}),
                    receipts=k.get('receipts', []), acceptances=k.get('acceptances', {}))
E = lambda c, s: c.of(s)['effective']

c = cv({})
check('no records: everything proposed', all(E(c, s) == 'proposed' for s in I0) and E(c, 'decision:mem/2') == 'proposed')
B = bundle(); c = cv(signed(B))
check('an agreed decision covers what its bundle recorded: ideas, loose ideas, evidence under them', [E(c, s) for s in ('idea-a', 'idea-b', 'idea-l', 'ev-a')] == ['agreed'] * 4 and c.of('ev-a')['covered_by'] == 'mem/2')
check('coverage is not a direct signature', c.of('idea-a')['direct'] is None)
check("other decisions' ideas, their techniques and homeless ideas stay proposed", [E(c, s) for s in ('idea-c', 'tech-c', 'idea-x')] == ['proposed'] * 3)
I2 = copy.deepcopy(I0); I2['ev-new'] = {'kind': 'evidence', 'statement': 'later', 'attached_to': ['idea-b'], 'rev': 'a999999999999999'}
check('evidence attached after agreement reads added_since_agreed', E(cv(signed(B), items=I2), 'ev-new') == 'added_since_agreed')
D2 = copy.deepcopy(D0); D2['mem/2']['ideas'].append('idea-x')
check('an idea filed under the decision after agreement reads added_since_agreed', E(cv(signed(B), decisions=D2), 'idea-x') == 'added_since_agreed')
I3 = copy.deepcopy(I0); I3['ev-a']['rev'] = 'e222222222222222'
check('C1 #3: a covered item whose file changed (sources, limits, provenance; same sentence) reads changed_since_agreed', E(cv(signed(B), items=I3), 'ev-a') == 'changed_since_agreed' and I3['ev-a']['statement'] == I0['ev-a']['statement'])
I4 = copy.deepcopy(I0); I4['ev-a']['attached_to'] = ['idea-b']
check('C1 #4: evidence re-attached to another idea under the same decision reads changed_since_agreed (via moved)', E(cv(signed(B), items=I4), 'ev-a') == 'changed_since_agreed')
D3 = copy.deepcopy(D0); D3['mem/2']['ideas'].remove('idea-b'); D3['mem/2']['loose'].append('idea-b')
check('C1 #4: an idea moved from ideas to loose reads changed_since_agreed', E(cv(signed(B), decisions=D3), 'idea-b') == 'changed_since_agreed')
D4 = copy.deepcopy(D0); D4['mem/2']['ideas'].remove('idea-a'); D4['mem/3']['ideas'].append('idea-a')
check('C1 #4: an idea re-homed to another decision is no longer covered by the old one', E(cv(signed(B), decisions=D4), 'idea-a') == 'proposed')
check('missing bundle: an agreed decision covers nothing (never dynamic)', E(cv(signed(None)), 'idea-a') == 'proposed' and cv(signed(None)).of('idea-a')['bundle_problem'] == 'agreed without a recorded bundle')
check('unknown bundle version covers nothing', E(cv(signed(bundle(v=2))), 'idea-a') == 'proposed')
check('bundle decision_rev not matching the decision text covers nothing', E(cv(signed(bundle(decision_text='Decision text v0'))), 'idea-a') == 'proposed')
Bt = bundle(); Bt['items'][0]['rev'] = 'a222222222222222'
check('a bundle whose fingerprint does not match its content covers nothing', E(cv(signed(Bt)), 'idea-a') == 'proposed')
check('decision text drift: reworded, covers nothing', E(cv(signed(B, text='Decision text v0')), 'decision:mem/2') == 'reworded' and E(cv(signed(B, text='Decision text v0')), 'idea-a') == 'proposed')
ag = {**signed(B), 'idea-b': {'state': 'read', 'statement': 'B says'}}; r = cv(ag).of('idea-b')
check('an explicit item record overrides the decision (read stays read)', r['effective'] == 'read' and r['decision_agreed_but_overridden'] is True)
check('withdrawal: no decision record, nothing covered', E(cv({}), 'idea-a') == 'proposed')
check('a direct signature on older text reads reworded', E(cv({'idea-a': {'state': 'agreed', 'statement': 'A said before'}}), 'idea-a') == 'reworded')
P1 = [{'id': 'idea-a@b9', 'concept': 'idea-a', 'before': 'A says', 'after': 'A says, reworded'}]
check('an accepted proposal-card rewording not yet applied stays agreed (applying)', E(cv({'idea-a': {'state': 'agreed', 'statement': 'A says, reworded'}}, proposals=P1, decided={'idea-a__b9': {'decision': 'accepted'}}), 'idea-a') == 'agreed')
P2 = [{'id': 'tech-c@b9', 'concept': 'tech-c', 'before': 'do', 'after': 'do, reworded'}]
check('R21: a proposal for a slug no longer a live idea does not make it agreed', E(cv({'tech-c': {'state': 'agreed', 'statement': 'do, reworded'}}, proposals=P2, decided={'tech-c__b9': {'decision': 'accepted'}}), 'tech-c') == 'reworded')
check('only the canonical key decision:<theme>/<n> counts', E(cv({'decision:mem~2': signed(B)['decision:mem/2']}), 'idea-a') == 'proposed')

# assessed additions: receipts bound to the agreement event, the item's rev and via, and the decision rev
def rc(**over):
    r = {'decision': 'mem/2', 'decision_rev': h16('Decision text v1'), 'bundle_at': AT, 'bundle_fp': B['fp'], 'item': 'ev-new', 'kind': 'evidence', 'rev': 'a999999999999999', 'via': 'idea-b', 'batch': 'b200'}
    r.update(over); return r
check('a matching receipt makes an addition assessed_since_agreed (not agreed)', E(cv(signed(B), items=I2, receipts=[rc()]), 'ev-new') == 'assessed_since_agreed')
check('C1 #1: a receipt from an earlier agreement event (withdrawn and agreed again) does not count', E(cv(signed(B, at='2026-12-09T00:00:00Z'), items=I2, receipts=[rc()]), 'ev-new') == 'added_since_agreed')
B2 = bundle(items=B['items'][:3])
check('C1 #1: a receipt for another bundle (different fingerprint, same time) does not count', E(cv(signed(B2), items=I2, receipts=[rc()]), 'ev-new') == 'added_since_agreed')
I5 = copy.deepcopy(I2); I5['ev-new']['rev'] = 'b999999999999999'
check('a receipt stops counting when the item changes again', E(cv(signed(B), items=I5, receipts=[rc()]), 'ev-new') == 'added_since_agreed')
check('a receipt for another item or decision does not count', E(cv(signed(B), items=I2, receipts=[rc(item='ev-a'), rc(decision='mem/3')]), 'ev-new') == 'added_since_agreed')

# receipts_for: the audit promotion rule
S = 'a' * 40
def fit(line=7, item='ev-new', verdict='fits', decision='mem/2', scope=True, snap=S): return {'log_line': line, 'snapshot': snap, 'fit': {'decision': decision, 'item': item, 'verdict': verdict, 'scope_unchanged': scope}}
REV = 'a' + '9' * 15
c2 = cv(signed(B), items=I2); DREV = h16('Decision text v1'); F = 'f' * 40
def ctx(rev=REV, item='ev-new', via='idea-b', drev=DREV, did='mem/2'): return {item: {'rev': rev, 'decision': did, 'decision_rev': drev, 'via': via}}
def fit(key=7, item='ev-new', verdict='fits', decision='mem/2', scope=True, snap=S): return {'key': key, 'snapshot': snap, 'fit': {'decision': decision, 'item': item, 'verdict': verdict, 'scope_unchanged': scope}}
def ingest(runs, ok=True, rev=REV, **k): return {'snapshot': S, 'judged': {**ctx(rev, **k), **ctx('e' + '1' * 15, 'ev-a', 'idea-a')}, 'runs': runs, 'key_ok': {7: ok}, 'min_runs': 2}
def final(runs, ok=True, key='change:evidence/ev-new.md', rev=REV): return {'snapshot': F, 'judged': ctx(rev), 'runs': runs, 'key_ok': {key: ok}, 'min_runs': 1}
R = lambda touched, sets, blocked=(), cov=c2: receipts_for(cov, 'b200', touched, sets, 'c' * 40, '2026-12-02', blocked)
T7 = [('ingest', 7, 'ev-new')]
args = lambda fr, ok=True: R(T7, {'ingest': ingest(fr, ok)})
out = args({1: [fit()], 2: [fit()]})
check('receipts_for: both runs judge fit at the context they saw, line correct: one receipt bound to the agreement event', len(out) == 1 and out[0]['bundle_at'] == AT and out[0]['bundle_fp'] == B['fp'] and out[0]['rev'] == REV and out[0]['stage'] == 'ingest')
check('C1 #2: one run unclear on fit: no receipt', args({1: [fit()], 2: [fit(verdict='unclear')]}) == [])
check('C1 #2: one run does_not_fit: no receipt', args({1: [fit()], 2: [fit(verdict='does_not_fit')]}) == [])
check('C1 #2: scope_unchanged false or missing: no receipt', args({1: [fit()], 2: [fit(scope=False)]}) == [] and args({1: [fit()], 2: [{**fit(), 'fit': {k: v for k, v in fit()['fit'].items() if k != 'scope_unchanged'}}]}) == [])
check('C1 #2: fit at another snapshot, for another item or decision: no receipt', args({1: [fit()], 2: [fit(snap='b' * 40)]}) == [] and args({1: [fit()], 2: [fit(item='ev-a')]}) == [] and args({1: [fit()], 2: [fit(decision='mem/3')]}) == [])
check('C1 #2: no fit field at all (source fidelity only): no receipt', args({1: [{'key': 7, 'snapshot': S}], 2: [{'key': 7, 'snapshot': S}]}) == [])
check('C1 #2: a line not merged correct: no receipt', args({1: [fit()], 2: [fit()]}, False) == [])
check('C1 #2: a single ingest run is not enough', args({1: [fit()]}) == [])
check('R: fit judged under an older decision text does not promote under the re-agreed decision', R(T7, {'ingest': ingest({1: [fit()], 2: [fit()]}, drev=h16('Decision text v0'))}) == [])
check('R: fit judged at another placement or another home decision does not promote', R(T7, {'ingest': ingest({1: [fit()], 2: [fit()]}, via='idea-a')}) == [] and R(T7, {'ingest': ingest({1: [fit()], 2: [fit()]}, did='mem/3')}) == [])
check('R: ingest fit at a revision the repair later changed does not qualify the repaired item', R(T7, {'ingest': ingest({1: [fit()], 2: [fit()]}, rev='b' + '9' * 15)}) == [])
TF = [('final', 'change:evidence/ev-new.md', 'ev-new')]
fk = 'change:evidence/ev-new.md'
check('R: an item changed or created in repair: final fit on its change obligation at the final revision, resolved: receipt from the final stage',
      [r['stage'] for r in R(TF, {'final': final({'final': [fit(key=fk, snap=F)]})})] == ['final'])
check('R: a resolved change obligation without a fit judgment does not qualify', R(TF, {'final': final({'final': [{'key': fk, 'snapshot': F}]})}) == [])
check('R: final fit unclear, or the change obligation not resolved: no receipt', R(TF, {'final': final({'final': [fit(key=fk, snap=F, verdict='unclear')]})}) == [] and R(TF, {'final': final({'final': [fit(key=fk, snap=F)]}, ok=False)}) == [])
check('R: final fit judged at a revision other than the current one: no receipt', R(TF, {'final': final({'final': [fit(key=fk, snap=F)]}, rev='c' + '9' * 15)}) == [])
check('R: an item whose original judgment was unclear is never promoted, even when its change is resolved and fits', R(TF, {'final': final({'final': [fit(key=fk, snap=F)]})}, blocked={'ev-new'}) == [])
check('receipts_for: an item still covered by the bundle gets no receipt', R([('ingest', 7, 'ev-a')], {'ingest': ingest({1: [fit(item='ev-a')], 2: [fit(item='ev-a')]})}) == [])
check('receipts_for: an item under a decision without a bundle gets no receipt', R(T7, {'ingest': ingest({1: [fit()], 2: [fit()]})}, cov=cv(signed(None), items=I2)) == [])

# answer acceptances: frozen proposal and exact answer event; the owner's record keeps the old text
APP = [{'question': 'q1', 'answer': 'a', 'option': 'Accept', 'answer_at': 'T1', 'proposal': 'idea-a@b9', 'concept': 'idea-a', 'before': 'A says, old', 'after': 'A says'}]
PP = [{'id': 'idea-a@b9', 'concept': 'idea-a', 'before': 'A says, old', 'after': 'A says'}]
L = lambda **o: {'q1': {'event': 'answered', 'answer': 'a', 'option': 'Accept', 'at': 'T1', **o}}
acc = answer_acceptances(APP, L(), PP)
r = cv({'idea-a': {'state': 'agreed', 'statement': 'A says, old', 'at': 'T0'}}, acceptances=acc).of('idea-a')
check('answer acceptance: owner record on the old text, file on the accepted text: agreed, marked accepted_in_answer, text_matches false',
      r['effective'] == 'agreed' and r['direct']['accepted_in_answer'] is True and r['direct']['text_matches'] is False)
check('answer acceptance stops when the answer is withdrawn, changed, re-given (new time) or its option wording differs',
      answer_acceptances(APP, L(event='withdrawn'), PP) == {} and answer_acceptances(APP, L(answer='b'), PP) == {} and answer_acceptances(APP, L(at='T2'), PP) == {} and answer_acceptances(APP, L(option='Other'), PP) == {})
check('answer acceptance never transfers to edited proposal wording', answer_acceptances(APP, L(), [{**PP[0], 'after': 'A says, edited'}]) == {} and answer_acceptances(APP, L(), []) == {})
r = cv({'idea-a': {'state': 'agreed', 'statement': 'A says, old', 'at': 'T0'}}, acceptances={}).of('idea-a')
check('without a valid acceptance the same state reads reworded', r['effective'] == 'reworded')
r = cv({'idea-a': {'state': 'agreed', 'statement': 'A says, old', 'at': 'T2'}}, acceptances=acc).of('idea-a')
check('R: a direct sign-off made after the answer (old wording signed again) supersedes the acceptance: reworded', r['effective'] == 'reworded' and r['direct']['accepted_in_answer'] is False)
r = cv({'idea-a': {'state': 'agreed', 'statement': 'A says, old'}}, acceptances=acc).of('idea-a')
check('R: a record with no time is not taken as older than the answer', r['effective'] == 'reworded')
r = cv({'idea-a': {'state': 'read', 'statement': 'A says, old', 'at': 'T0'}}, acceptances=acc).of('idea-a')
check('an explicit read still wins over an acceptance', r['effective'] == 'read')
def partial(drop=None, **over):
    b = bundle(); b.update(over)
    if drop: b.pop(drop)
    b['fp'] = bundle_fp(b); return b
for name, b in (('no build commit', partial('build')), ('no build date', partial('built')), ('build not a commit hash', partial(build='HEAD')),
                ('an item that is not an object', partial(items=['not-an-object'])), ('an item missing via', partial(items=[{'id': 'idea-a', 'kind': 'idea', 'rev': 'a' + '1' * 15}])),
                ('an item listed twice', partial(items=bundle()['items'] + [bundle()['items'][0]])), ('an evidence via an idea outside the bundle', partial(items=[{'id': 'ev-a', 'kind': 'evidence', 'rev': 'e' + '1' * 15, 'via': 'idea-a'}])),
                ('an idea via something other than idea or loose', partial(items=[{'id': 'idea-a', 'kind': 'idea', 'rev': 'a' + '1' * 15, 'via': 'idea-b'}])),
                ('an unknown kind', partial(items=[{'id': 'idea-a', 'kind': 'hub', 'rev': 'a' + '1' * 15, 'via': 'idea'}])), ('a malformed rev', partial(items=[{'id': 'idea-a', 'kind': 'idea', 'rev': 'xyz', 'via': 'idea'}])),
                ('no item list', partial(drop='items')), ('a malformed decision_rev', partial(decision_rev='nope'))):
    try: e = E(cv(signed(b)), 'idea-a'); ok = e == 'proposed'
    except Exception as x: ok = False; e = repr(x)
    check(f'R: a partial or malformed bundle ({name}) covers nothing and does not crash', ok, e)
check('R: version True (equal to 1 in Python) is not version 1: covers nothing, as in the Atlas', E(cv(signed(partial(v=True))), 'idea-a') == 'proposed' and E(cv(signed(partial(v=1.0))), 'idea-a') == 'proposed')
B0 = bundle(items=[]); c0 = cv(signed(B0))
check('R: a complete bundle with no items is valid: it covers nothing, and a first addition reads added_since_agreed', c0.bundle('mem/2')[0] is not None and E(c0, 'idea-a') == 'added_since_agreed')
ag_noat = signed(B); ag_noat['decision:mem/2'].pop('at')
check('R: an agreement record without a valid time covers nothing', E(cv(ag_noat), 'idea-a') == 'proposed')
check('any_valid_bundle: false with no decision sign-offs (the live state), true with a valid bundle', not any_valid_bundle(cv({})) and any_valid_bundle(cv(signed(B))) and not any_valid_bundle(cv(signed(None))))
IA = copy.deepcopy(I0); IA['idea-a']['statement'] = 'A says'
def arn(ledger, at='T0'):
    acc = answer_acceptances(APP, ledger, PP)
    return accepted_rewordings_now(Coverage(ag={'idea-a': {'state': 'agreed', 'statement': 'A says, old', 'at': at}}, decisions=copy.deepcopy(D0), items=copy.deepcopy(IA), proposals=PP, decided={}, receipts=[], acceptances=acc))
check('signals predicate: a valid answer acceptance is accepted now', arn(L()) == {'idea-a': ('A says', 'T1')})
check('signals predicate: a withdrawn or changed answer is not', arn(L(event='withdrawn')) == {} and arn(L(answer='b')) == {})
check('signals predicate: a later explicit sign-off overrides the answer', arn(L(), at='T2') == {})
print(f'{sum(res)}/{len(res)} cases pass'); sys.exit(0 if all(res) else 1)
