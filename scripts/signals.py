# signals.py: capture failure signals from real use (idea close-the-production-loop, owner decision
# sources/owner/2026-11-19-production-loop.md). Automatic only: every source below is a record the work already leaves.
#   ./sb signals            capture, update review/signals/, print anomalies; exit 1 if capture itself failed
#   ./sb signals --quiet    same, print only anomalies and the one-line summary (used by ./sb batch close and fix)
# Signals (the owner's three):
#   rework           a verifier judged an ingest decision wrong (review/verify-<b>.jsonl, merged file); a git revert
#   escaped-defect   a later batch corrects an earlier batch's work: a log line whose why cites "verifier bN" written
#                    outside bN's own fix batch (f-bN). Heuristic: it can miss corrections that cite no batch, and it
#                    only informs, so it may under-approximate (approximate-toward-the-cheap-error).
#   against-signed   a commit changes the statement of an idea the owner had signed, to text he did not accept (git history)
# Escalation (scripts/production_loop.py route): one batch at level C is a note; one batch at level A or B is a candidate for
# a credibility check, and once confirmed credible (review/signals/credible.jsonl) starts containment and a trial at once
# (owner answer severity-exception-for-harness-trials = b); a second independent batch makes a trial candidate. Ranked by
# cost level (A irreversible, B compounding, C reversible; controls-follow-cost-level), level A first.
# Uncertainty, the other ranking factor, is not measured yet: the digest says so instead of inventing it.
# No silent failure (no-silent-failure): the digest records when capture last ran and what each source returned; a source
# that cannot be read is an error, not zero signals.
import sys, os, json, glob, re, subprocess, datetime, collections, hashlib, math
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
judged = collections.Counter()  # per batch: decisions judged (missed items excluded), the denominator for rework rates
for f in glob.glob(P('review', 'verify-*.jsonl')):
    if re.search(r'\.\d+\.jsonl$', f): continue
    for l in open(f):
        try: v = json.loads(l)
        except Exception: continue
        if v.get('action') != 'missed': judged[os.path.basename(f)[7:-6]] += 1

# 1b. rework: git reverts
r = subprocess.run(['git', '-C', P(), 'log', '--format=%h%x09%s'], capture_output=True, text=True)
if r.returncode: errors.append('git log failed: ' + r.stderr.strip()[:200])
else:
    n = 0
    for line in r.stdout.splitlines():
        h, s = line.split('\t', 1)
        if s.startswith('Revert'): n += 1; add('rework:revert', None, 'revert:' + h, s)
    sources['git reverts'] = n

# 2. escaped defects, from the log
ne = 0; loglines = collections.Counter()
try:
    for i, l in enumerate(open(P('log.jsonl'))):
        if not l.strip(): continue
        j = json.loads(l); b = str(j.get('batch') or ''); why = str(j.get('why') or ''); loglines[b] += 1
        for m in set(re.findall(r'verifier (b\d+)', why)):
            if b not in (m, 'f-' + m, 'f-fix-' + m) and not b.startswith('f-' + m + '-'):
                ne += 1; add('escaped-defect', b, f'log{i+1}:{m}', f"{j.get('concept')}: found in {b}, from {m}: {why}")
except Exception as e: errors.append(f'log.jsonl line {i+1}: {e}')
sources['later corrections citing an earlier batch'] = ne

# 3. against-signed, from git history, not from log lines: log.jsonl is written by the agents being checked
# (records-out-of-the-agents-reach), so an agent that rewrote a signed statement could also omit or edit its log line.
# For every commit that touched an idea file, compare the statement before and after with the sign-offs held at the
# parent commit. A change counts unless the new text is one the owner accepted (review/proposal-decisions.json).
# Also checked now: a signed idea whose current text differs from the signed text. Remaining reach: git history and
# agreed.json are in the repo; the Atlas db is the record no agent writes, and each pull refreshes agreed.json from it.
def stmt(t):
    if t is None: return None
    parts = t.split('\n---\n', 1)  # frontmatter, then body; the statement is the body before its first heading
    return parts[1].strip().split('\n## ')[0].strip() if t.startswith('---') and len(parts) == 2 else None
def cat(specs):
    r = subprocess.run(['git', '-C', P(), 'cat-file', '--batch'], input=('\n'.join(specs) + '\n').encode(), capture_output=True)
    if r.returncode: raise RuntimeError('git cat-file failed: ' + r.stderr.decode()[:200])
    out, o = [], r.stdout; i = 0
    for _ in specs:
        nl = o.index(b'\n', i); hdr = o[i:nl].decode(); i = nl + 1
        if hdr.endswith(' missing') or ' ambiguous' in hdr: out.append(None); continue
        n = int(hdr.split()[2]); out.append(o[i:i + n].decode('utf-8', 'replace')); i += n + 1
    return out
accepted = collections.defaultdict(set)
for k, v in json.load(open(P('review', 'proposal-decisions.json'))).items():
    if v.get('decision') == 'accepted':  # (text, epoch accepted): an acceptance excuses only edits made after it
        accepted[k.split('@')[0]].add(((v.get('after') or '').strip(), datetime.datetime.fromisoformat(v['at'].replace('Z', '+00:00')).timestamp() if v.get('at') else 0))
# a rewording the owner accepted in a question answer (review/answer-applications.json) counts as accepted from the answer's
# time, but only while the shared predicate (coverage.direct accepted_in_answer: frozen proposal, exact answer event, no
# later direct sign-off) holds now; lint and the Atlas apply the same one
try:
    import coverage as _cv
    for _slug, (_after, _at) in _cv.accepted_rewordings_now().items():
        accepted[_slug].add((_after.strip(), datetime.datetime.fromisoformat(_at.replace('Z', '+00:00')).timestamp()))
except Exception as e: errors.append(f'answer acceptances: {e}')
def ok_text(slug, text, when=float('inf')): return any(t == text and at <= when for t, at in accepted[slug])
na = nc = 0
# Signed when: a sign-off's own time ('at'), from every committed version of agreed.json and the current one, so an edit
# made after the owner signed in the Atlas but before the next pull still counts (the b25 rewordings were such a case).
signs = collections.defaultdict(list)  # slug -> [(epoch signed, statement)]
def take(d):
    for k, v in (d or {}).items():
        if ':' in k or v.get('state') != 'agreed' or not v.get('at'): continue
        t = datetime.datetime.fromisoformat(v['at'].replace('Z', '+00:00')).timestamp()
        if (t, v.get('statement')) not in signs[k]: signs[k].append((t, v.get('statement')))
r = subprocess.run(['git', '-C', P(), 'log', '--format=%H', '--', 'consumption/agreed.json'], capture_output=True, text=True)
if r.returncode: errors.append('git log agreed.json failed')
else:
    for txt in cat([f'{h}:consumption/agreed.json' for h in r.stdout.split()]):
        try: take(json.loads(txt) if txt else {})
        except Exception as e: errors.append(f'old agreed.json unreadable: {e}')
take(json.load(open(P('consumption', 'agreed.json'))))
def signed_then(slug, text, when): return any(t <= when and st == text for t, st in signs.get(slug, []))
cache_f = os.path.join(OUT, 'signed-history.json'); cache = json.load(open(cache_f)) if os.path.exists(cache_f) else {}
from production_loop import history_key, route, confirmed_signals
key = history_key(signs, accepted)  # recompute when any sign-off record or accepted text changes, not only their number
if cache.get('_signs') != key: cache = {'_signs': key}
r = subprocess.run(['git', '-C', P(), 'log', '--format=C %H %ct %P', '--name-only', '--', 'concepts/'], capture_output=True, text=True)
if r.returncode: errors.append('git log concepts/ failed: ' + r.stderr.strip()[:200])
else:
    commits, cur = [], None
    for line in r.stdout.splitlines():
        if line.startswith('C '): parts = line.split(); cur = (parts[1], int(parts[2]), parts[3] if len(parts) > 3 else None, []); commits.append(cur)
        elif line.strip().startswith('concepts/') and line.endswith('.md') and cur: cur[3].append(line.strip())
    try:
        for h, when, parent, files in commits:
            if h in cache or not parent: continue
            hits = []
            olds = cat([f'{parent}:{f}' for f in files]); news = cat([f'{h}:{f}' for f in files])
            for f, o, n_ in zip(files, olds, news):
                slug = f[len('concepts/'):-3]; b4, af = stmt(o), stmt(n_)
                if b4 and af and af != b4 and signed_then(slug, b4, when) and not ok_text(slug, af, when):
                    hits.append({'concept': slug, 'before': b4[:200], 'after': af[:200]})
            cache[h] = hits
        nc = len(commits)
    except Exception as e: errors.append(f'signed-history check: {e}')
    for h, hits in cache.items():
        if h.startswith('_'): continue
        for x in hits: na += 1; add('against-signed', None, f'git:{h[:12]}:{x["concept"]}', f"{x['concept']}: signed statement changed in commit {h[:12]} without an accepted proposal")
json.dump(cache, open(cache_f, 'w'))
from store import ideas, agreed as _agreed
C = ideas(); drift = 0
for slug, a in _agreed().items():
    if a.get('state') == 'agreed' and slug in C and C[slug].statement != a.get('statement') and not ok_text(slug, C[slug].statement):
        drift += 1; add('against-signed', None, f'now:{slug}:{hashlib.sha256(C[slug].statement.encode()).hexdigest()[:10]}', f'{slug}: current statement differs from the signed text')
sources[f'signed statements changed without an accepted proposal (git history, {nc} commits)'] = na
sources['signed ideas whose current text differs from the signed text'] = drift

# escalate
old = json.load(open(STATE)) if os.path.exists(STATE) else None
seen = set(old['seen']) if old else set()
classes = {}
for s in sig:
    c = classes.setdefault(s['class'], {'level': s['level'], 'batches': set(), 'n': 0, 'examples': [], 'ids': set()})
    c['n'] += 1; c['batches'].add(s['batch']); c['ids'].add(s['id'])
    if len(c['examples']) < 3: c['examples'].append(s['what'])
# Escalation (owner rule 2026-11-19, rate rule accepted 2026-11-21): a class seen in one batch is a note; its second
# independent batch makes it a trial candidate. A class already established (in two or more batches before the recent
# window) is a trial candidate only while its recent rate is above its own baseline: the recent rate's 95% Wilson lower
# bound exceeds the baseline's upper bound. Otherwise it is "established": known, not rising. Level A ignores this:
# every new level A signal is an anomaly.
WINDOW = 5
def bnum(b):
    m = re.search(r'b(\d+)', str(b or '')); return int(m.group(1)) if m else None
def wilson(k, n, z=1.96):
    if not n: return (0.0, 1.0)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return ((c - h) / d, (c + h) / d)
order = sorted({bnum(b) for b in judged if bnum(b) is not None})
recent = set(order[-WINDOW:])
def denom(cls, nums):
    src = loglines if cls == 'escaped-defect' else judged
    return sum(v for b, v in src.items() if bnum(b) in nums)
def status(c, cls=None):
    nums = {bnum(b) for b in c['batches'] if bnum(b) is not None}
    c['confirmed'] = sorted(c['ids'] & CONFIRMED)
    r0 = route(c['level'], len(c['batches']), bool(c['confirmed']))
    if r0 != 'trial': return r0
    base_b = nums - recent
    if cls is None or len(base_b) < 2 or c['level'] == 'A': return 'trial'
    kr = sum(1 for s in sig if s['class'] == cls and bnum(s['batch']) in recent)
    kb = sum(1 for s in sig if s['class'] == cls and bnum(s['batch']) not in recent and bnum(s['batch']) is not None)
    nr, nb = denom(cls, recent), denom(cls, set(order) - recent)
    c['rate'] = {'recent': [kr, nr], 'baseline': [kb, nb]}
    return 'trial' if nr and wilson(kr, nr)[0] > wilson(kb, nb)[1] else 'established'
_cf = os.path.join(OUT, 'credible.jsonl')
CONFIRMED = confirmed_signals([json.loads(l) for l in open(_cf) if l.strip()] if os.path.exists(_cf) else [], {s['id'] for s in sig})
for k, c in classes.items(): c['status'] = status(c, k)
anoms = []
if old is not None:
    for s in sig:
        if s['id'] not in seen and s['level'] == 'A': anoms.append(f"level A {s['class']}: {s['what']}")
    for k, c in classes.items():
        if c['status'] in ('credibility_check', 'requires_containment_trial') and old['status'].get(k) != c['status']:
            anoms.append(f"{k}: level {c['level']} {'confirmed credible signal(s) ' + ', '.join(c['confirmed']) + ': requires containment and a trial' if c['status'] == 'requires_containment_trial' else 'single occurrence: requires a credibility check (review/signals/credible.jsonl)'}")
        if c['status'] == 'trial' and old['status'].get(k) != 'trial': anoms.append(f"{k}: now a trial candidate ({'rate above its baseline' if c.get('rate') else 'second independent batch'})")
    new = [s for s in sig if s['id'] not in seen]
else:
    new = []  # first run: baseline, every existing signal recorded as seen
now = datetime.datetime.now().isoformat(timespec='seconds')
json.dump({'last_run': now, 'seen': sorted(s['id'] for s in sig), 'status': {k: c['status'] for k, c in classes.items()}, 'sources': sources, 'errors': errors},
          open(STATE, 'w'), indent=1)
with open(os.path.join(OUT, 'new.jsonl'), 'a') as fh:
    for s in new: fh.write(json.dumps({**s, 'captured': now}) + '\n')

# digest
rank = sorted(classes.items(), key=lambda kv: (kv[1]['status'] not in ('trial', 'requires_containment_trial', 'credibility_check'), kv[1]['level'], -len(kv[1]['batches'])))
d = [f'# Signals digest', f'Captured {now}{" (baseline: first run)" if old is None else ""}. Errors: {len(errors)}.', '',
     '## Sources read', *[f'- {k}: {v}' for k, v in sources.items()], *[f'- ERROR {e}' for e in errors], '',
     f'## New since last run: {len(new)}', *[f"- [{s['level']}] {s['class']} ({s['batch']}): {s['what'][:160]}" for s in new[:40]], '',
     '## Anomalies', *([f'- {a}' for a in anoms] or ['- none']), '',
     f'## Trial queue (trial candidates first, then by level; recent = last {WINDOW} judged batches; uncertainty not measured yet)',
     *[f"- [{c['level']}] {k}: {c['status']}, {len(c['batches'])} batches, {c['n']} signals" + (f"; recent {c['rate']['recent'][0]}/{c['rate']['recent'][1]} vs baseline {c['rate']['baseline'][0]}/{c['rate']['baseline'][1]}" if c.get('rate') else '') for k, c in rank], '',
     'Not captured yet: corrections the owner makes in sessions (no record is written); agent actions against signed ideas',
     'in other projects (needs a check per project).']
open(os.path.join(OUT, 'digest.md'), 'w').write('\n'.join(d) + '\n')
for a in anoms: print('ANOMALY', a)
for e in errors: print('SIGNALS ERROR', e)
_as = sorted(x['id'] for x in sig if x['class'] == 'against-signed')
print(f"signals: {len(sig)} total, {len(new)} new, {len(anoms)} anomalies, {len(errors)} errors; against-signed active {len(_as)} ({', '.join(_as) or 'none'}); digest review/signals/digest.md")
sys.exit(1 if errors else 0)
