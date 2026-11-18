# rules.py: content rules a verifier kept finding broken (exp-verifier-subtle and production b150), as code.
#   ./sb rules --scan          count violations per batch over the whole log (writes review/runs/rules-scan/)
#   used by lint.py: only ENFORCED rules (R3) are errors, for log lines of batch b167 on (RULES_FROM). R1, R2 and R4
#   stay here for the scan only: check-content-rules found their flags were almost all correct items.
# R1 reword-without-cause: a refine/partial that changes a statement must carry "reword_quote", verbatim from the source,
#    the sentence that forces the change (an added example never does).
# R2 finding-without-measurement: an evidence item of kind finding states a number or a count word.
# R3 attach-without-home: an attach/refine whose store_gap says no idea covers the item; log it as "hold" instead.
# R4 hedge-lost (warning): a hedge in the line's source quote ("can", "up to", "median", "one study", ...) that the
#    evidence statement it created or extended does not keep.
import sys, os, re, json, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *
RULES_FROM = 167
ENFORCED = {'R3'}  # check-content-rules: sampled precision R1 0/20, R2 2/20, R3 10/20, R4 0/20
COUNT = re.compile(r'\d|\b(none|no|zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|half|twice|all|every|most|majority|minority)\b', re.I)
NOHOME = re.compile(r'no (existing )?idea (yet )?covers|no idea in the store covers', re.I)
HEDGES = ['can', 'could', 'may', 'might', 'up to', 'median', 'one study', 'in one', 'about', 'roughly', 'approximately', 'some',
          'often', 'once', 'preliminary', 'not significant', 'single run', 'one run', 'on average', 'at most', 'at least']
def bnum(b): m = re.match(r'b(\d+)$', b or ''); return int(m.group(1)) if m else None
def hedges(t): t = ' ' + norm(t) + ' '; return {h for h in HEDGES if f' {h} ' in t}

def check(L, E, only=None):
    """Violations as (rule, log line number or None, batch, slug, detail). only: a batch id to restrict to."""
    out = []
    for n, x in enumerate(L, 1):
        b = x.get('batch')
        if only and b != only: continue
        a = x.get('action'); c = x.get('concept')
        if a in ('refine', 'partial') and x.get('statement_after') and x.get('statement_after') != x.get('statement_before') and x.get('statement_before'):
            rq = x.get('reword_quote'); t = note_text(x['source']) if x.get('source') else None
            if not rq or t is None or norm(rq) not in norm(t):
                out.append(('R1', n, b, c, 'statement changed with no reword_quote from the source'))
        if a in ('attach', 'refine') and NOHOME.search(str(x.get('store_gap') or '')):
            out.append(('R3', n, b, c, 'store_gap says no idea covers this; log it as "hold", do not attach'))
        if a in ('attach', 'new') and c in E and x.get('quote'):
            lost = hedges(x['quote']) - hedges(E[c].statement)
            if lost: out.append(('R4', n, b, c, 'hedge in the quote not in the statement: ' + ', '.join(sorted(lost))))
    # R2 per evidence item, dated by the batch of its first History line
    for s, d in E.items():
        if d.fm.get('kind') != 'finding' or COUNT.search(d.statement): continue
        h = d.lines('History'); m = re.match(r'- \S+ (b\d+)', h[0]) if h else None; b = m.group(1) if m else None
        if only and b != only: continue
        out.append(('R2', None, b, s, 'finding states no number or count'))
    return out

if __name__ == '__main__' and '--scan' in sys.argv:
    L = [json.loads(l) for l in open(P('log.jsonl')) if l.strip()]
    E = evidence(); v = check(L, E)
    by = collections.Counter(r for r, *_ in v)
    per_batch = collections.defaultdict(collections.Counter)
    for r, n, b, c, _ in v: per_batch[b or '?'][r] += 1
    lines = collections.Counter(x.get('batch') for x in L)
    rewords = sum(1 for x in L if x.get('action') in ('refine', 'partial') and x.get('statement_before') and x.get('statement_after') and x['statement_before'] != x['statement_after'])
    attaches = sum(1 for x in L if x.get('action') in ('attach', 'refine'))
    creating = sum(1 for x in L if x.get('action') in ('attach', 'new') and x.get('concept') in E and x.get('quote'))
    findings = sum(1 for d in E.values() if d.fm.get('kind') == 'finding')
    res = {'log_lines': len(L), 'violations': dict(by),
           'denominators': {'R1_statement_changes_on_refine': rewords, 'R3_attach_or_refine_lines': attaches, 'R4_evidence_lines_with_quote': creating, 'R2_findings': findings},
           'rates': {'R1': round(by['R1'] / rewords, 3) if rewords else None, 'R2': round(by['R2'] / findings, 3), 'R3': round(by['R3'] / attaches, 3), 'R4': round(by['R4'] / creating, 3) if creating else None},
           'top_batches': {r: sorted(((b, cnt[r]) for b, cnt in per_batch.items() if cnt[r]), key=lambda x: -x[1])[:5] for r in ('R1', 'R2', 'R3', 'R4')}}
    os.makedirs(P('review', 'runs', 'rules-scan'), exist_ok=True)
    json.dump(res, open(P('review', 'runs', 'rules-scan', 'result.json'), 'w'), indent=1)
    with open(P('review', 'runs', 'rules-scan', 'violations.jsonl'), 'w') as f:
        for r, n, b, c, dt in v: f.write(json.dumps({'rule': r, 'log_line': n, 'batch': b, 'slug': c, 'detail': dt}) + '\n')
    print(json.dumps({k: res[k] for k in ('violations', 'denominators', 'rates')}))
