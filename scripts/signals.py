# signals.py: capture failure signals from real use (idea close-the-production-loop, owner decision
# sources/owner/2026-11-19-production-loop.md). Automatic only: every source below is a record the work already leaves.
#   ./sb signals            capture, update review/signals/, print anomalies; exit 1 if capture itself failed
#   ./sb signals --quiet    same, print only anomalies and the one-line summary (used by ./sb batch close and fix)
# Signals (the owner's three):
#   rework           a verifier judged an ingest decision wrong (review/verify-<b>.jsonl, merged file); a git revert
#   escaped-defect   a later batch corrects an earlier batch's work: a log line whose why cites "verifier bN" written
#                    outside bN's own fix batch (f-bN). Heuristic: it can miss corrections that cite no batch, and it
#                    only informs, so it may under-approximate (approximate-toward-the-cheap-error).
#   against-signed   a log line rewrites the statement of an idea the owner had signed, outside an accepted proposal (batch "p")
# Escalation: one batch with a class is a note; a second independent batch with the same class makes it a trial candidate,
# ranked by cost level (A irreversible, B compounding, C reversible; controls-follow-cost-level), level A first.
# Uncertainty, the other ranking factor, is not measured yet: the digest says so instead of inventing it.
# No silent failure (no-silent-failure): the digest records when capture last ran and what each source returned; a source
# that cannot be read is an error, not zero signals.
import sys, os, json, glob, re, subprocess, datetime
sys.path.insert(0, os.path.dirname(__file__)); from store import P
QUIET = '--quiet' in sys.argv
OUT = P('review', 'signals'); os.makedirs(OUT, exist_ok=True)
STATE = os.path.join(OUT, 'state.json')
LEVEL = {'against-signed': 'A', 'escaped-defect': 'B', 'rework:support': 'B', 'rework:use': 'B', 'rework:layer': 'B',
         'rework:kind': 'B', 'rework:placement': 'B', 'rework:retrieval': 'C', 'rework:wording': 'C', 'rework:extraction': 'C',
         'rework:revert': 'B'}
errors, sources, sig = [], {}, []
def add(cls, batch, sid, what): sig.append({'id': sid, 'class': cls, 'level': LEVEL.get(cls, 'C'), 'batch': batch, 'what': what[:300]})

# 1. rework: verifier wrong verdicts (merged files only; per-run .1/.2 files are inputs to the merge)
n = 0
for f in sorted(glob.glob(P('review', 'verify-*.jsonl'))):
    if re.search(r'\.\d+\.jsonl$', f): continue
    b = os.path.basename(f)[7:-6]
    for i, l in enumerate(open(f)):
        if not l.strip(): continue
        try: j = json.loads(l)
        except Exception as e: errors.append(f'{f}:{i+1}: unreadable verify line ({e})'); continue
        if j.get('verdict') == 'wrong':
            n += 1; add(f"rework:{j.get('failure') or 'other'}", b, f"{b}:{j.get('log_line')}:{j.get('concept')}", f"{j.get('concept')}: {j.get('why') or ''}")
sources['verifier wrong verdicts'] = n

# 1b. rework: git reverts
r = subprocess.run(['git', '-C', P(), 'log', '--format=%h%x09%s'], capture_output=True, text=True)
if r.returncode: errors.append('git log failed: ' + r.stderr.strip()[:200])
else:
    n = 0
    for line in r.stdout.splitlines():
        h, s = line.split('\t', 1)
        if s.startswith('Revert'): n += 1; add('rework:revert', None, 'revert:' + h, s)
    sources['git reverts'] = n

# 2 and 3 from the log
signed = json.load(open(P('consumption', 'agreed.json')))
signed = {k for k, v in signed.items() if v.get('state') == 'agreed' and ':' not in k}
ne = na = 0; cand = []
try:
    for i, l in enumerate(open(P('log.jsonl'))):
        if not l.strip(): continue
        j = json.loads(l); b = str(j.get('batch') or ''); why = str(j.get('why') or '')
        for m in set(re.findall(r'verifier (b\d+)', why)):
            if b not in (m, 'f-' + m, 'f-fix-' + m) and not b.startswith('f-' + m + '-'):
                ne += 1; add('escaped-defect', b, f'log{i+1}:{m}', f"{j.get('concept')}: found in {b}, from {m}: {why}")
        if j.get('statement_before') and j.get('concept') in signed and b != 'p' and j.get('statement_before') != j.get('statement_after'):
            cand.append((i + 1, b, j))
except Exception as e: errors.append(f'log.jsonl line {i+1}: {e}')
# a candidate counts only if the idea was signed, with exactly the text being replaced, when the line was written:
# compare against agreed.json in the parent of the commit that added the line (today's sign-offs would flag edits made
# before the owner signed). Cached per line, since history does not change.
cache_f = os.path.join(OUT, 'signed-at-time.json'); cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
for ln, b, j in cand:
    k = str(ln)
    if k not in cache:
        bl = subprocess.run(['git', '-C', P(), 'blame', '--porcelain', '-L', f'{ln},{ln}', 'log.jsonl'], capture_output=True, text=True)
        if bl.returncode: errors.append(f'git blame log.jsonl:{ln} failed'); continue
        h = bl.stdout.split()[0]
        ag = subprocess.run(['git', '-C', P(), 'show', f'{h}^:consumption/agreed.json'], capture_output=True, text=True)
        try: then = json.loads(ag.stdout) if ag.returncode == 0 else {}
        except Exception: then = {}
        a = then.get(j['concept']) or {}
        cache[k] = a.get('state') == 'agreed' and a.get('statement') == j['statement_before']
    if cache[k]: na += 1; add('against-signed', b, f'log{ln}', f"{j['concept']}: signed statement rewritten in {b}: {j.get('why') or ''}")
json.dump(cache, open(cache_f, 'w'))
sources['later corrections citing an earlier batch'] = ne
sources['signed statements rewritten outside a proposal'] = na
# against-signed is checked only against current sign-offs and only in this store; other projects need their own check.

# escalate
old = json.load(open(STATE)) if os.path.exists(STATE) else None
seen = set(old['seen']) if old else set()
classes = {}
for s in sig:
    c = classes.setdefault(s['class'], {'level': s['level'], 'batches': set(), 'n': 0, 'examples': []})
    c['n'] += 1; c['batches'].add(s['batch'])
    if len(c['examples']) < 3: c['examples'].append(s['what'])
def status(c): return 'trial' if len(c['batches']) >= 2 else 'note'
anoms = []
if old is not None:
    for s in sig:
        if s['id'] not in seen and s['level'] == 'A': anoms.append(f"level A {s['class']}: {s['what']}")
    for k, c in classes.items():
        if status(c) == 'trial' and old['status'].get(k) != 'trial': anoms.append(f"{k} reached a second independent batch: now a trial candidate")
    new = [s for s in sig if s['id'] not in seen]
else:
    new = []  # first run: baseline, every existing signal recorded as seen
now = datetime.datetime.now().isoformat(timespec='seconds')
json.dump({'last_run': now, 'seen': sorted(s['id'] for s in sig), 'status': {k: status(c) for k, c in classes.items()}, 'sources': sources, 'errors': errors},
          open(STATE, 'w'), indent=1)
with open(os.path.join(OUT, 'new.jsonl'), 'a') as fh:
    for s in new: fh.write(json.dumps({**s, 'captured': now}) + '\n')

# digest
rank = sorted(classes.items(), key=lambda kv: (kv[1]['level'], -len(kv[1]['batches'])))
d = [f'# Signals digest', f'Captured {now}{" (baseline: first run)" if old is None else ""}. Errors: {len(errors)}.', '',
     '## Sources read', *[f'- {k}: {v}' for k, v in sources.items()], *[f'- ERROR {e}' for e in errors], '',
     f'## New since last run: {len(new)}', *[f"- [{s['level']}] {s['class']} ({s['batch']}): {s['what'][:160]}" for s in new[:40]], '',
     '## Anomalies', *([f'- {a}' for a in anoms] or ['- none']), '',
     '## Trial queue (level, then independent batches; uncertainty not measured yet)',
     *[f"- [{c['level']}] {k}: {len(c['batches'])} batches, {c['n']} signals, {status(c)}" for k, c in rank], '',
     'Not captured yet: corrections the owner makes in sessions (no record is written); agent actions against signed ideas',
     'in other projects (needs a check per project).']
open(os.path.join(OUT, 'digest.md'), 'w').write('\n'.join(d) + '\n')
for a in anoms: print('ANOMALY', a)
for e in errors: print('SIGNALS ERROR', e)
print(f"signals: {len(sig)} total, {len(new)} new, {len(anoms)} anomalies, {len(errors)} errors; digest review/signals/digest.md")
sys.exit(1 if errors else 0)
