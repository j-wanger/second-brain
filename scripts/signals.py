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
# Escalation: one batch with a class is a note; a second independent batch with the same class makes it a trial candidate,
# ranked by cost level (A irreversible, B compounding, C reversible; controls-follow-cost-level), level A first.
# Uncertainty, the other ranking factor, is not measured yet: the digest says so instead of inventing it.
# No silent failure (no-silent-failure): the digest records when capture last ran and what each source returned; a source
# that cannot be read is an error, not zero signals.
import sys, os, json, glob, re, subprocess, datetime, collections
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

# 2. escaped defects, from the log
ne = 0
try:
    for i, l in enumerate(open(P('log.jsonl'))):
        if not l.strip(): continue
        j = json.loads(l); b = str(j.get('batch') or ''); why = str(j.get('why') or '')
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
key = f'{sum(len(v) for v in signs.values())}/{sum(len(v) for v in accepted.values())}'  # recompute when new sign-off records arrive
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
        drift += 1; add('against-signed', None, f'now:{slug}:{hash(C[slug].statement) & 0xffffffff:x}', f'{slug}: current statement differs from the signed text')
sources[f'signed statements changed without an accepted proposal (git history, {nc} commits)'] = na
sources['signed ideas whose current text differs from the signed text'] = drift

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
