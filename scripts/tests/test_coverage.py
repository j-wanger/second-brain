# test_coverage.py: effective sign-off coverage under the existing owner rule (scripts/coverage.py), on injected data, so
# no live sign-off is created: decision agreement covers its ideas and their evidence, decision text drift covers nothing,
# an item's own record (an explicit override) wins, an accepted rewording being applied stays agreed, and the canonical
# decision key decision:<theme>/<n> is what is looked up (pull restores it from the database id with ~).
#   uv run --with pyyaml python scripts/tests/test_coverage.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from coverage import Coverage
D = {'mem/2': {'statement': 'Decision text v1', 'ideas': ['idea-a', 'idea-b'], 'loose': ['idea-l']}, 'mem/3': {'statement': 'Other', 'ideas': ['idea-c'], 'loose': []}}
I = {'idea-a': {'kind': 'idea', 'statement': 'A says', 'attached_to': []}, 'idea-b': {'kind': 'idea', 'statement': 'B says', 'attached_to': []},
     'idea-l': {'kind': 'idea', 'statement': 'L says', 'attached_to': []}, 'idea-c': {'kind': 'idea', 'statement': 'C says', 'attached_to': []},
     'ev-a': {'kind': 'evidence', 'statement': 'found', 'attached_to': ['idea-a']}, 'tech-c': {'kind': 'technique', 'statement': 'do', 'attached_to': ['idea-c']},
     'idea-x': {'kind': 'idea', 'statement': 'homeless', 'attached_to': []}}
res = []
def check(name, cond): res.append(bool(cond)); print(('ok   ' if cond else 'FAIL ') + name)
cv = lambda ag, **k: Coverage(ag=ag, decisions=D, items=I, proposals=k.get('proposals', []), decided=k.get('decided', {}))
c = cv({})
check('no records: everything proposed, nothing covered', all(c.of(s)['effective'] == 'proposed' for s in I) and c.of('decision:mem/2')['effective'] == 'proposed')
c = cv({'decision:mem/2': {'state': 'agreed', 'statement': 'Decision text v1'}})
check('an agreed decision covers its ideas (ideas and loose lists) and evidence attached to them',
      [c.of(s)['effective'] for s in ('idea-a', 'idea-b', 'idea-l', 'ev-a')] == ['agreed'] * 4 and c.of('idea-a')['covered_by'] == 'mem/2' and c.of('ev-a')['covered_by'] == 'mem/2')
check('coverage is not a direct signature: direct stays None for a covered idea', c.of('idea-a')['direct'] is None)
check('other decisions\' ideas, their techniques and homeless ideas stay proposed', [c.of(s)['effective'] for s in ('idea-c', 'tech-c', 'idea-x')] == ['proposed'] * 3)
c = cv({'decision:mem/2': {'state': 'agreed', 'statement': 'Decision text v0 (before an edit)'}})
check('decision text drift: the decision reads reworded and covers nothing', c.of('decision:mem/2')['effective'] == 'reworded' and c.of('idea-a')['effective'] == 'proposed')
c = cv({'decision:mem/2': {'state': 'agreed', 'statement': 'Decision text v1'}, 'idea-b': {'state': 'read', 'statement': 'B says'}})
r = c.of('idea-b')
check('an explicit item record overrides decision coverage (read stays read) and says the decision was overridden', r['effective'] == 'read' and r['covered_by'] is None and r['decision_agreed_but_overridden'] is True)
c = cv({'idea-a': {'state': 'agreed', 'statement': 'A said before'}})
check('a direct signature on older text reads reworded (exact signed text is distinct from coverage)', c.of('idea-a')['effective'] == 'reworded' and c.of('idea-a')['direct']['text_matches'] is False)
P = [{'id': 'idea-a@b9', 'concept': 'idea-a', 'before': 'A says', 'after': 'A says, reworded'}]
c = cv({'idea-a': {'state': 'agreed', 'statement': 'A says, reworded'}}, proposals=P, decided={'idea-a__b9': {'decision': 'accepted'}})
check('an accepted rewording not yet applied stays agreed (applying), as in the Atlas', c.of('idea-a')['effective'] == 'agreed' and c.of('idea-a')['direct']['applying'] is True)
c = cv({'decision:mem~2': {'state': 'agreed', 'statement': 'Decision text v1'}})
check('only the canonical key decision:<theme>/<n> counts; a raw database id with ~ is not a sign-off', c.of('idea-a')['effective'] == 'proposed')
P2 = [{'id': 'tech-c@b9', 'concept': 'tech-c', 'before': 'do', 'after': 'do, reworded'}]
c = cv({'tech-c': {'state': 'agreed', 'statement': 'do, reworded'}}, proposals=P2, decided={'tech-c__b9': {'decision': 'accepted'}})
check('R21: an accepted proposal for a slug that is no longer a live idea (a demoted technique) does not make it agreed; it reads reworded',
      c.of('tech-c')['effective'] == 'reworded' and c.of('tech-c')['direct']['applying'] is False)
print(f'{sum(res)}/{len(res)} cases pass'); sys.exit(0 if all(res) else 1)
