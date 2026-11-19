# lint.py: checks the store rules in code and names each failure. Exit 1 on any error.
# Usage: ./sb lint [--batch ID] [--agent]
#   --batch ID  also check that batch's log lines (quotes, manifest coverage)
#   --agent     also check that only agent-writable paths changed since HEAD
import sys, re, json, subprocess, os
sys.path.insert(0, os.path.dirname(__file__)); from store import *
args = sys.argv[1:]
batch = args[args.index('--batch') + 1] if '--batch' in args else None
E, W = [], []
err = lambda f, m: E.append(f'{f}: {m}')
warn = lambda f, m: W.append(f'{f}: {m}')

C, ce = load('concepts'); V, ve = load('evidence'); H, he = load('hubs')
for f, m in ce + ve + he: err(f, m)
live = {k for k, d in C.items() if d.live}
evid = {k for k, d in V.items() if d.live}
L = log()
AG = agreed()

# --- merge damage: a union merge of two lanes that created the same file leaves duplicate keys or conflict markers
for d in list(C.values()) + list(V.values()) + list(H.values()):
    head_ = d.text.split('---', 2)[1] if d.text.startswith('---') else ''
    keys = re.findall(r'^([A-Za-z_]+):', head_, re.M)
    dup = sorted({k for k in keys if keys.count(k) > 1})
    if dup: err(d.path, f'duplicate frontmatter keys {dup} (two lanes wrote this file; merge them into one item)')
    if re.search(r'^(<<<<<<<|>>>>>>>|=======$)', d.text, re.M): err(d.path, 'merge conflict markers')
    for l in d.overflow:
        if len(l.split()) > 40 and not l.startswith('- +'): err(d.path, f'line past the counted ones is {len(l.split())} words (cap 40): {l[:60]}')
    for sec in ('Implementations', 'Sources'):
        ls = d.lines(sec)
        if len(ls) != len(set(ls)): err(d.path, f'duplicate lines under {sec} (merge them)')

# --- concepts (ideas)
def words(s): return len(s.split())
for s, d in C.items():
    if not d.live: continue
    f = d.path; fm = d.fm
    for k in ('name', 'kind', 'hubs'):
        if not fm.get(k): err(f, f'missing frontmatter key "{k}"')
    if 'parent' not in fm: err(f, 'missing frontmatter key "parent" (use null)')
    if not d.statement: err(f, 'empty statement')
    signed = AG.get(s, {}).get('statement') == d.statement  # signed-off text is grandfathered: rewording it resets the sign-off
    if words(d.statement) > 40: (warn if signed else err)(f, f'statement {words(d.statement)} words (cap 40)' + (' but signed off as is' if signed else '; cut words, keep the vocabulary'))
    if len(re.findall(r'[.!?](\s|$)', d.statement)) > 2: (warn if signed else err)(f, 'statement has more than 2 sentences' + (' but signed off as is' if signed else ''))
    if re.search(PERSON_WORDS, d.statement, re.I): err(f, 'statement uses "we/our/us"; state it for anyone')
    if d.body_words > 250 and 'cap_exempt' in d.fm: W.append(f'{f}: over cap ({d.body_words}/250), exempt: {d.fm["cap_exempt"]}')
    elif d.body_words > 250: err(f, f'body {d.body_words} words excluding History (cap 250; Implementations lines past the first 8, and case-to-avoid lines, are not counted); shorten your own new text, never rewrite other sources\' lines')
    p = fm.get('parent')
    if p:
        if p not in live: err(f, f'parent "{p}" is not a live concept')
        seen, cur = {s}, p
        while cur and cur in C:
            if cur in seen: err(f, f'parent cycle through {cur}'); break
            seen.add(cur); cur = C[cur].fm.get('parent')
    hs = fm.get('hubs') or []
    if sum(1 for h in hs if h.get('role') == 'primary') != 1: err(f, 'needs exactly one hub with role: primary')
    for h in hs:
        if h.get('hub') not in H: err(f, f'hub "{h.get("hub")}" does not exist in hubs/ (propose a hub instead: see PROCESS.md)')
    for r in fm.get('relations') or []:
        if r.get('to') not in live: err(f, f'relation to "{r.get("to")}" which is not a live concept')
        if r.get('type') not in REL_TYPES: err(f, f'relation type "{r.get("type")}" not in {sorted(REL_TYPES)}')
    srcs = d.sources()
    if not srcs: err(f, 'no source: every idea needs at least one Implementations line with a notes/items path')
    for sp in srcs:
        if note_text(sp) is None: err(f, f'source {sp} does not exist in ~/na-na-research')
    impl = d.lines('Implementations')
    if len(impl) > 9 and not any(re.search(r'\+\d+ more', l) for l in impl): warn(f, f'{len(impl)} Implementations lines; keep 8 and count the rest')
    for l in impl:
        if l.startswith('- child:'): err(f, 'child: lines are derived by code; remove them')
        if 'bound:' in l and not l.startswith('- bound: '): err(f, f'"bound:" must open the line ("- bound: <path>: ..."); an instance of the failure the idea warns against is not a bound, mark it "(the case to avoid)": {l[:70]}')
    if re.search(PROJECT_WORDS, d.text): err(f, f'project or person name in brain layer: "{re.search(PROJECT_WORDS, d.text).group(0)}"; move it to consumption/projects/')
    if not d.lines('History'): err(f, 'no History')

# --- evidence
for s, d in V.items():
    if not d.live: continue
    f = d.path; fm = d.fm
    if fm.get('kind') not in ('finding', 'technique'): err(f, 'kind must be finding or technique')
    at = fm.get('attached_to') or []
    if not at: err(f, 'attached_to is empty')
    for a in at:
        tgt = V.get(a.get('to'))
        if tgt is not None and tgt.live and tgt.fm.get('kind') == 'technique':  # a finding may limit or support one technique (owner, b157)
            if fm.get('kind') != 'finding' or a.get('as') not in ('evidence+', 'evidence-', 'mixed'): err(f, f'only a finding, as evidence+ or evidence-, may attach to the technique "{a.get("to")}"')
        elif a.get('to') not in live: err(f, f'attached to "{a.get("to")}" which is not a live concept')
        if a.get('as') not in ATTACH_AS: err(f, f'attached as "{a.get("as")}" not in {sorted(ATTACH_AS)}')
    if words(d.statement) > 40: err(f, f'statement {words(d.statement)} words (cap 40)')
    if d.body_words > 150 and 'cap_exempt' in d.fm: W.append(f'{f}: over cap ({d.body_words}/150), exempt: {d.fm["cap_exempt"]}')
    elif d.body_words > 150: err(f, f'body {d.body_words} words excluding History (cap 150; Sources lines past the first 6 are not counted)')
    if not d.sources(): err(f, 'no source line')
    if re.search(PROJECT_WORDS, d.text): err(f, 'project or person name in brain layer')
    if s in live: err(f, f'slug "{s}" exists both as concept and evidence')
    # numbers must come from the sources (verifier b6): every number in the statement appears in one of its notes
    texts = ' '.join(norm(note_text(sp) or '') for sp in d.sources())
    h0 = d.lines('History')[0] if d.lines('History') else ''
    m0 = re.match(r'- \S+ b(\d+):', h0); strict = bool(m0 and int(m0.group(1)) >= 7)
    for num in sorted(set(re.findall(r'(?<![\w.])\d+(?:\.\d+)?(?![\w])', d.statement))):
        if len(num) < 2 and '.' not in num: continue  # single digits are too common to check
        if not re.search(r'(?<![\d.])' + re.escape(num) + r'(?![\d])', texts):
            (err if strict else warn)(f, f'number {num} in the statement is not in any of its source notes')

# --- hubs
for s, d in H.items():
    if d.fm.get('type') != 'problem': err(d.path, 'type must be problem')
    if d.fm.get('status') not in ('agreed', 'proposed'): err(d.path, 'status must be agreed (signed off) or proposed (promoted, unsigned)')
    if not any(primary_hub(c) == s for c in C.values() if c.live): warn(d.path, 'no idea has this hub as primary')
    if re.search(PROJECT_WORDS, d.text): err(d.path, 'project or person name in a hub')

# --- consumption: projects and features governed by ideas
GOV = {'met', 'partial', 'gap'}
try: PJ, FT = projects(), features()
except Exception as e: PJ, FT = {}, {}; err('consumption/projects', f'unparseable project or feature: {e}')
for k, d in FT.items():
    f = d.path; fm = d.fm
    if fm.get('project') not in PJ: err(f, f'project "{fm.get("project")}" has no project.md')
    if fm.get('status') not in ('built', 'partial', 'planned'): err(f, 'status must be built, partial or planned')
    if words(d.statement) > 40: err(f, f'statement {words(d.statement)} words (cap 40)')
    gov = fm.get('governed_by') or []
    if not gov: warn(f, 'governed by no idea')
    for g in gov:
        c = g.get('concept')
        if c not in live: err(f, f'governed by "{c}", which is not a live idea'); continue
        if g.get('status') not in GOV: err(f, f'governance status "{g.get("status")}" not in {sorted(GOV)}')
        if AG.get(c, {}).get('state') != 'agreed': warn(f, f'governed by {c}, which is not signed off')
        elif AG[c].get('statement') != C[c].statement: warn(f, f'{c} was reworded since sign-off; re-check this feature against the new text')
        if g.get('status') == 'met' and check_kind(g.get('check')) != 'code': warn(f, f'{c}: met, but the check is not code ("{g.get("check")}"): a claim, not a verification')
        if g.get('status') != 'met' and not any(l.startswith(f'- {c}:') for l in d.lines('Gaps')): err(f, f'{c} is {g.get("status")} but has no line under ## Gaps')
    if fm.get('status') == 'built':
        repo = os.path.expanduser(PJ.get(fm.get('project')).fm.get('repo') or '') if fm.get('project') in PJ else ''
        for path in fm.get('implemented_in') or []:
            if repo and not os.path.exists(os.path.join(repo, path)): err(f, f'implemented_in path {path} does not exist in {repo}')
for p, c, _ in applies():
    if c not in live and c not in evid: warn(f'consumption/projects/{p}/applies.md', f'line for "{c}", which is not a live idea or evidence item')

# --- log
known = set(C) | set(V)
for n, x in enumerate(L, 1):
    for k in ('batch', 'action', 'why'):
        if k not in x: err(f'log.jsonl:{n}', f'missing "{k}"')
    if x.get('action') not in ACTIONS: err(f'log.jsonl:{n}', f'action "{x.get("action")}" not in {sorted(ACTIONS)}')
    if x.get('action') in ('new', 'refine', 'partial', 'merge', 'parent', 'attach') and x.get('concept') not in known:
        err(f'log.jsonl:{n}', f'concept "{x.get("concept")}" has no file')
    if 'statement_before' in x and 'statement_after' not in x: err(f'log.jsonl:{n}', 'statement_before without statement_after')

# --- quotes (quote-bound): from batch b4 on, every new/refine/attach line carries a verbatim quote from its source
def qbatch(b): m = re.match(r'b(\d+)$', b or ''); return m and int(m.group(1)) >= 4
for n, x in enumerate(L, 1):
    if not qbatch(x.get('batch')) or x.get('action') not in ('new', 'refine', 'partial', 'attach'): continue
    if batch and x['batch'] != batch: continue
    qt, src = x.get('quote'), x.get('source')
    if not qt: err(f'log.jsonl:{n}', f'{x.get("concept")}: no "quote" (verbatim words from the source that support this decision)'); continue
    t = note_text(src or '')
    if t is None: err(f'log.jsonl:{n}', f'source {src} not found'); continue
    if norm(qt) not in norm(t): err(f'log.jsonl:{n}', f'{x.get("concept")}: quote not found verbatim in {src}: "{qt[:80]}"')
    if words(qt) > 40: err(f'log.jsonl:{n}', 'quote over 40 words')

# --- content rules (scripts/rules.py): errors for batches from b167, R4 a warning
import rules as _rules
for r, n, b, c, dt in _rules.check(L, {k: d for k, d in V.items() if d.live}, only=batch):
    if r not in _rules.ENFORCED: continue  # check-content-rules: R1, R2 and R4 flagged mostly correct items
    bn = _rules.bnum(b)
    if r == 'R4' or bn is None or bn < _rules.RULES_FROM: (warn if r == 'R4' and bn and bn >= _rules.RULES_FROM else (lambda *a: None))(f'log.jsonl:{n}' if n else str(c), f'{r} {c}: {dt}')
    else: err(f'log.jsonl:{n}' if n else f'evidence/{c}.md', f'{r} {c}: {dt}')

# --- themes (THEMES.md): the top layer; each condenses hubs into one reading
import themes_pack as _tp, collections, glob
_live_items = {k for k, d in C.items() if d.live} | {k for k, d in V.items() if d.live}
for _f in sorted(glob.glob(P('themes', '*.md'))):
    _d = Doc(_f); _t = _d.slug
    _ismap = _t == 'map'  # themes/map.md: the page above the seven (THEMES.md v3)
    if not _ismap and _t not in _tp.THEMES: err(_f, f'theme "{_t}" is not in scripts/themes_pack.py THEMES'); continue
    if _d.fm.get('status') not in ('proposed', 'agreed'): err(_f, 'status must be proposed or agreed')
    _summary = _d.text.split('\n---\n', 1)[-1].strip().split('\n## ')[0].strip()
    if len(_summary.split()) > 80: err(_f, f'summary {len(_summary.split())} words (cap 80)')
    _secw = {}
    for _s2 in ('\n' + _d.text.split('\n---\n', 1)[-1]).split('\n## ')[1:]:
        _h, _, _r = _s2.partition('\n'); _secw[_h.strip()] = len(_r.split())
    _v3 = '## What to try next' in _d.text  # v3 format (THEMES.md, 2026-11-19); v2 files keep the old checks until rewritten
    _need = ('History',) if _ismap else (('Strategy', 'Where being wrong costs most', 'What to try next', 'Tensions and open questions', 'Where our projects stand', 'History') if _v3 else ('Strategy', 'Tensions and open questions', 'Where our projects stand', 'History'))
    for _sec in _need:
        if _sec not in _secw: err(_f, f'missing section "## {_sec}"')
    if _ismap and len(_d.text.split('\n## History')[0].split('\n---\n', 1)[-1].split()) > 900: err(_f, 'map over 900 words')
    if _v3:
        for _sec, _lo, _hi in (('Strategy', 700, 1200), ('Where being wrong costs most', 100, 250), ('What to try next', 100, 250), ('Tensions and open questions', 0, 350), ('Where our projects stand', 0, 300)):
            if _sec in _secw and not (_lo <= _secw[_sec] <= _hi * 1.05): err(_f, f'section "{_sec}" is {_secw[_sec]} words ({_lo}-{_hi})')
    if _v3 or _ismap:
        _m = re.search(r'\b\d+\s+(findings?|for|against|mixed)\b', _d.text.split('\n## History')[0])
        if _m: err(_f, f'finding count in the reading ("{_m.group(0)}"): link the evidence instead (THEMES.md v3)')
    if _ismap:
        _cites = set(re.findall(r'\[\[([a-z0-9-]+)\]\]', _d.text))
        for _c in sorted(_cites - _live_items): err(_f, f'[[{_c}]] is not a live idea or evidence item')
        continue
    _cites = set(re.findall(r'\[\[([a-z0-9-]+)\]\]', _d.text))
    for _c in sorted(_cites - _live_items): err(_f, f'[[{_c}]] is not a live idea or evidence item')
    for _s, _c in C.items():
        if _c.live and AG.get(_s, {}).get('state') == 'agreed' and _tp.theme_of(_c) == _t and _s not in _cites:
            err(_f, f'signed idea {_s} (theme {_t}) is not cited')
    for _s, _c in C.items():  # a signed idea with real support is never shown only through its limits (theme second checks, 2026-11-18)
        if not (_c.live and AG.get(_s, {}).get('state') == 'agreed' and _tp.theme_of(_c) == _t): continue
        _sup = {k for k, v in V.items() if v.live and any(a.get('to') == _s and a.get('as') in ('evidence+', 'mixed') for a in v.fm.get('attached_to') or [])}
        _lim = {k for k, v in V.items() if v.live and any(a.get('to') == _s and a.get('as') == 'evidence-' for a in v.fm.get('attached_to') or [])}
        if len(_sup) >= 3 and (_lim & _cites) and not (_sup & _cites): err(_f, f'signed idea {_s} is shown only through its limits: {len(_lim & _cites)} finding(s) against cited, none of its {len(_sup)} supporting findings; cite one beside them')
    _brain = _d.text.split('\n## Where our projects stand')[0]
    if re.search(PROJECT_WORDS, _brain): err(_f, f'project or person name outside "Where our projects stand": "{re.search(PROJECT_WORDS, _brain).group(0)}"')
for _s, _c in C.items():  # every live idea names one theme (owner decision 2026-11-18)
    if _c.live and _tp.theme_of(_c) not in _tp.THEMES: err(_c.path, f'theme "{_tp.theme_of(_c)}" must be one of {sorted(_tp.THEMES)} (see review/themes/theme-definitions.md)')

# --- integrity (scripts/integrity.py): warnings only until each check's precision is measured
import integrity as _ig
for _r, _i, _e, _x in _ig.check(C, V):
    if _r == 'I1': err(f'evidence/{_e}.md', f'I1 {_i}: attached both for and against; attach once as mixed')
    elif _r == 'I3': warn(f'concepts/{_i}.md' if _r == 'I3' else f'evidence/{_e}.md', f'{_r} {_i}: {_x}')

# --- agreed statements: a change needs a logged before/after, and resets Jake's sign-off
AG = agreed()
for s, a in AG.items():
    if a.get('state') != 'agreed' or s not in C: continue
    if C[s].statement != a.get('statement'):
        err(C[s].path, 'signed-off statement changed: restore the signed text exactly and file the new wording with ./sb propose (the owner accepts or rejects it)')
        for c, d in C.items():
            if d.live and d.fm.get('parent') == s and AG.get(c, {}).get('state') == 'agreed':
                warn(d.path, f'agreed under the old text of its parent {s}; check it still only adds to the parent')

# --- append-only: History lines and log.jsonl may only grow (compared with git HEAD)
def head(path):
    r = subprocess.run(['git', 'show', f'HEAD:{path}'], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None
old_log = head('log.jsonl')
if old_log is not None and not open(P('log.jsonl')).read().startswith(old_log): err('log.jsonl', 'existing lines were changed or removed (append only)')
changed = set(subprocess.run(['git', 'diff', '--name-only', 'HEAD', '--', 'concepts', 'evidence'], cwd=ROOT, capture_output=True, text=True).stdout.split())
for d in list(C.values()) + list(V.values()):
    if d.path not in changed: continue  # unchanged since HEAD: nothing to compare
    o = head(d.path)
    if o is None: continue
    oh = [l for l in o.split('## History')[-1].split('\n') if l.startswith('- ')] if '## History' in o else []
    if d.lines('History')[:len(oh)] != oh: err(d.path, 'History lines changed or removed (append only)')

# --- batch coverage: every preregistered source has a log line
if batch:
    mp = P('runs', f'{batch}.json')
    if not os.path.exists(mp): err(f'runs/{batch}.json', 'no manifest: write it before the batch starts')
    else:
        man = json.load(open(mp))
        done = {x.get('source') for x in L if x.get('batch') == batch}
        for s in man['sources']:
            if s not in done: err(f'runs/{batch}.json', f'source {s} has no log line')

# --- agent may only touch its paths
if '--agent' in args:
    st = subprocess.run(['git', 'status', '--porcelain'], cwd=ROOT, capture_output=True, text=True).stdout.split('\n')
    for l in filter(None, st):
        path = l[3:].split(' -> ')[-1]
        if path.startswith(('review/verify-', 'extract/')): continue  # written by a verifier or extractors running alongside
        if not re.match(r'(concepts/|evidence/|hubs/proposed/|consumption/projects/[\w-]+/applies\.md$|log\.jsonl$|review/rewording-proposals\.jsonl$)', path): err(path, 'outside the paths an ingest agent may write')

# cap_exempt is set on main only, when restoring other sources' lines verbatim cannot fit; an agent may not add it
if '--agent' in args:
    for path in subprocess.run(['git', 'diff', '-U0', 'HEAD', '--', 'concepts', 'evidence'], cwd=ROOT, capture_output=True, text=True).stdout.split('\n'):
        if path.startswith('+cap_exempt'): err('concepts/evidence', 'cap_exempt is set on main only; shorten your own new text instead')
for w in W: print('WARN ', w)
for e in E: print('ERROR', e)
print(f'lint: {len(E)} errors, {len(W)} warnings, {len(live)} live ideas, {len(evid)} evidence items, {len(H)} hubs')
sys.exit(1 if E else 0)
