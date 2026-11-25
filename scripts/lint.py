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
changed = set(subprocess.run(['git', 'diff', '--name-only', 'HEAD', '--', 'concepts', 'evidence'], cwd=ROOT, capture_output=True, text=True).stdout.split())
added_files = set(subprocess.run(['git', 'ls-files', '--others', '--exclude-standard', '--', 'concepts', 'evidence'], cwd=ROOT, capture_output=True, text=True).stdout.split()) | \
    set(subprocess.run(['git', 'diff', '--name-only', '--diff-filter=A', 'HEAD', '--', 'concepts', 'evidence'], cwd=ROOT, capture_output=True, text=True).stdout.split())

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
    if '_COV' not in globals():
        import coverage as _covmod; _COV = _covmod.Coverage(ag=AG)
    if not gov: warn(f, 'governed by no idea')
    for g in gov:
        c = g.get('concept')
        if c not in live: err(f, f'governed by "{c}", which is not a live idea'); continue
        if g.get('status') not in GOV: err(f, f'governance status "{g.get("status")}" not in {sorted(GOV)}')
        # effective coverage under the existing owner rule (scripts/coverage.py): a direct sign-off on the current text, or an
        # agreed decision covering the idea, makes it eligible; a direct record on older text is not current agreement.
        # Signed-text protection (below and in propose/consolidate) stays direct only.
        _e = _COV.of(c)
        if (_e.get('direct') or {}).get('state') == 'reworded': warn(f, f'{c} was reworded since sign-off; re-check this feature against the new text')
        elif _e.get('effective') not in _covmod.EFFECTIVE_ELIGIBLE: warn(f, f'governed by {c}, which is not signed off (directly, by an agreed decision\'s bundle, or assessed since)' + (f' [{_e.get("effective")}]' if _e.get('effective') not in ('proposed', None) else ''))
        if g.get('status') == 'met' and check_kind(g.get('check'), os.path.expanduser(PJ[fm['project']].fm.get('repo') or '') if fm.get('project') in PJ else None) != 'code': warn(f, f'{c}: met, but the check is not code ("{g.get("check")}"): a claim, not a verification')
        if g.get('status') != 'met' and not any(l.startswith(f'- {c}:') for l in d.lines('Gaps')): err(f, f'{c} is {g.get("status")} but has no line under ## Gaps')
    if fm.get('status') == 'built':
        repo = os.path.expanduser(PJ.get(fm.get('project')).fm.get('repo') or '') if fm.get('project') in PJ else ''
        for path in fm.get('implemented_in') or []:
            if repo and not os.path.exists(os.path.join(repo, path)): err(f, f'implemented_in path {path} does not exist in {repo}')
for p, c, _ in applies():
    if c not in live and c not in evid: warn(f'consumption/projects/{p}/applies.md', f'line for "{c}", which is not a live idea or evidence item')

# --- propagate-invalidation: what depends on an idea is flagged when the idea is put in doubt
#   counter-evidence (evidence-) added after a feature was last edited -> that feature's verdict on the idea is stale
#   a signed idea reworded since sign-off -> evidence attached to it and applies lines citing it are flagged too
def _git_times(fmt_args, paths):
    out, cur = {}, None
    for l in subprocess.run(['git', 'log', *fmt_args, '--name-only', '--format=@%ct', '--', *paths], cwd=ROOT, capture_output=True, text=True).stdout.split('\n'):
        if l.startswith('@'): cur = int(l[1:])
        elif l.strip() and l.strip() not in out: out[l.strip()] = cur
    return out
_ev_created = _git_times(['--diff-filter=A', '--reverse'], ['evidence'])  # oldest add first, so each file keeps its first creation time
_feat_changed = _git_times([], ['consumption/projects'])
import collections as _co
_against = _co.defaultdict(list)
for s, d in V.items():
    if d.live:
        for a in d.fm.get('attached_to') or []:
            if a.get('as') == 'evidence-': _against[a.get('to')].append(s)
for k, d in FT.items():
    tf = _feat_changed.get(d.path)
    if tf is None: continue
    for g in d.fm.get('governed_by') or []:
        c = g.get('concept')
        if g.get('status') not in ('met', 'partial'): continue
        newer = [e for e in _against.get(c, []) if (_ev_created.get(f'evidence/{e}.md') or 0) > tf]
        if newer: warn(d.path, f'STALE {c}: counter-evidence added after this feature was last reviewed ({", ".join(sorted(newer)[:3])}{" ..." if len(newer) > 3 else ""}); re-check its {g.get("status")} verdict')
_reworded = {s for s, a in AG.items() if a.get('state') == 'agreed' and s in C and C[s].statement != a.get('statement')}
for s, d in V.items():
    if d.live and any(a.get('to') in _reworded for a in d.fm.get('attached_to') or []):
        warn(d.path, f'STALE attached to {", ".join(sorted({a.get("to") for a in d.fm.get("attached_to") or []} & _reworded))}, reworded since sign-off; check the attachment still holds')
for p, c, _ in applies():
    if c in _reworded: warn(f'consumption/projects/{p}/applies.md', f'STALE line for {c}, reworded since sign-off; check it still applies')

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
def fmbatch(b): return bool(re.match(r'(f|m)-', b or ''))  # fix and merge-repair lines: checked when they carry a quote (quote-check, 2026-11-22)
for n, x in enumerate(L, 1):
    if not (qbatch(x.get('batch')) or fmbatch(x.get('batch'))) or x.get('action') not in ('new', 'refine', 'partial', 'attach'): continue
    if batch and x['batch'] != batch: continue
    qt, src = x.get('quote'), x.get('source')
    if not qt and fmbatch(x.get('batch')): continue
    if not qt: err(f'log.jsonl:{n}', f'{x.get("concept")}: no "quote" (verbatim words from the source that support this decision)'); continue
    t = note_text(src or '')
    if t is None: err(f'log.jsonl:{n}', f'source {src} not found'); continue
    if norm(qt) not in norm(t): err(f'log.jsonl:{n}', f'{x.get("concept")}: quote not found verbatim in {src}: "{qt[:80]}"')
    if words(qt) > 40 and not fmbatch(x.get('batch')): err(f'log.jsonl:{n}', 'quote over 40 words')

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
    # Themes no longer gate ideas or evidence (owner answer theme-cite-gate = a, 2026-11-25,
    # sources/owner/2026-11-25-answer-theme-cite-gate-answered-cfc741868f06.md): the two admission gates (every signed idea
    # cited by its theme; a signed idea never shown only through its limits) are removed. Decisions govern and are audited
    # instead (./sb decisions check, decisions/*/ audit fields); signed-text protection is unchanged.
    _brain = _d.text.split('\n## Where our projects stand')[0]
    if re.search(PROJECT_WORDS, _brain): err(_f, f'project or person name outside "Where our projects stand": "{re.search(PROJECT_WORDS, _brain).group(0)}"')
for _s, _c in C.items():  # every live idea names one theme (owner decision 2026-11-18)
    if _c.live and _tp.theme_of(_c) not in _tp.THEMES: err(_c.path, f'theme "{_tp.theme_of(_c)}" must be one of {sorted(_tp.THEMES)} (see review/themes/theme-definitions.md)')

# --- decisions (owner choice 2026-11-23): every live idea has one home decision. Warning until PROCESS.md makes placing a
# new idea part of ingest (a harness change for the owner); then an error for new ideas.
import decisions as _dcs
if os.path.isdir(_dcs.DD):
    _home = _dcs.homes()
    for _s, _c in C.items():
        if _c.live and len(_home.get(_s, [])) != 1: warn(_c.path, f'idea has {len(_home.get(_s, []))} home decisions (decisions/*/*.md "ideas" or "loose", or decisions/loose.md); give it exactly one')

# --- integrity (scripts/integrity.py): warnings only until each check's precision is measured
import integrity as _ig
for _r, _i, _e, _x in _ig.check(C, V):
    if _r == 'I1': err(f'evidence/{_e}.md', f'I1 {_i}: attached both for and against; attach once as mixed')
    elif _r == 'I3': warn(f'concepts/{_i}.md' if _r == 'I3' else f'evidence/{_e}.md', f'{_r} {_i}: {_x}')

# --- admission part 3 (lesson-reach-needs-independent-cases): an unsigned idea needs two independent sources, counting
#     its own lines and the evidence attached to it (technique, evidence+, mixed); an owner decision counts as signed
import collections as _co2
_supp = _co2.defaultdict(set)
for s, d in V.items():
    if d.live:
        for a in d.fm.get('attached_to') or []:
            if a.get('as') in ('technique', 'evidence+', 'mixed'): _supp[a.get('to')] |= independent_sources(d)
for s, d in C.items():
    if not d.live or AG.get(s, {}).get('state') == 'agreed' or any(x.startswith('sources/owner/') for x in d.sources()): continue
    n_ = len(independent_sources(d) | _supp.get(s, set()))
    if n_ < 2 and d.path in added_files: err(d.path, f'A3 {s}: a new idea with {n_} independent source; log the item as hold (PROCESS.md step 4) until a second independent source arrives')
    elif n_ < 2: warn(d.path, f'A3 {s}: {n_} independent source; the admission test asks for two or the owner\'s signature (review/second-source/result.json)')

# --- agreed statements: a change needs a logged before/after, and resets Jake's sign-off
AG = agreed()
import coverage as _covacc; _ACC = _covacc.answer_acceptances(); _ACCOV = _covacc.Coverage(ag=AG, acceptances=_ACC)
for s, a in AG.items():
    if a.get('state') != 'agreed' or s not in C: continue
    _acc = _ACC.get(s)  # a rewording the owner accepted in a question answer: the one predicate coverage.direct applies
    if C[s].statement != a.get('statement') and _acc and (_ACCOV.direct(s, C[s].statement, s) or {}).get('accepted_in_answer'):
        W.append(f'{C[s].path}: statement is the rewording the owner accepted in answer {_acc["question"]} ({_acc["source"]}); the owner record keeps the old text')
    elif C[s].statement != a.get('statement'):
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
        # dependency sources: notes a batch must cite to carry out its preregistered sources (an owner answer naming the note
        # it acts on). Each must be added by a documented amendment that says where it was named before the batch opened;
        # the preregistered sources list itself is never rewritten.
        def _git(*a): return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True)
        def _amendment_ok(a):
            # the evidence, not the claim: the declaring file existed at the batch's start commit (or an ancestor of it), names
            # each dependency path, and each dependency note existed there too
            pr = a.get('preregistered_in') if isinstance(a, dict) else None
            deps_ = (a.get('added') or {}).get('dependency_sources') if isinstance(a, dict) and isinstance(a.get('added'), dict) else None
            if not (isinstance(pr, dict) and re.fullmatch(r'[0-9a-f]{40}', str(pr.get('commit', ''))) and isinstance(pr.get('path'), str) and pr['path']
                    and a.get('retrospective') is True and a.get('reason') and isinstance(deps_, list) and deps_): return set()
            start = man.get('start_commit') or ''
            if not re.fullmatch(r'[0-9a-f]{40}', start) or _git('merge-base', '--is-ancestor', pr['commit'], start).returncode != 0: return set()
            blob = _git('show', f"{pr['commit']}:{pr['path']}")
            if blob.returncode != 0: return set()
            return {d for d in deps_ if isinstance(d, str) and d in blob.stdout and _git('cat-file', '-e', f"{pr['commit']}:{d}").returncode == 0}
        amended = set().union(*[_amendment_ok(a) for a in man.get('amendments') or []]) if man.get('amendments') else set()
        deps = set(man.get('dependency_sources') or [])
        for s in sorted(deps - amended): err(f'runs/{batch}.json', f'dependency source {s} has no valid amendment: a retrospective record whose preregistered_in {{commit, path}} is the start commit or its ancestor, names this path, and where the note existed')
        for s in sorted(x for x in done - set(man['sources']) - (deps & amended) if x):
            err(f'runs/{batch}.json', f'log lines cite {s}, which is not in the manifest (preregister it, or log it in its own batch)')

# --- Implementations and Sources lines (derived-knowledge-checkable-against-origin, append-only-memory)
def numnorm(s): return re.sub(r'(?<=\d),(?=\d{3}\b)', '', s)
SRCLINE = re.compile(r'- (?:bound: )?((?:sources|notes)/\S+?\.md):\s*(.*)')
import functools
@functools.lru_cache(maxsize=None)
def _note_nums(path):
    t = note_text(path)
    return None if t is None else numnorm(norm(t))
# numbers checked by hand against the notes (format, derived, or from another note the line names): review/runs/number-lines-checked.json
_NUM_OK = {}
if os.path.exists(P('review', 'runs', 'number-lines-checked.json')):
    for _x in json.load(open(P('review', 'runs', 'number-lines-checked.json'))):
        if _x.get('class') in ('format', 'derived', 'other_source') and _x.get('source'):
            _NUM_OK.setdefault(_x['source'], set()).update(str(n) for n in _x.get('numbers') or [])
def line_numbers_missing(l):
    m = SRCLINE.match(l)
    if not m: return []
    tn = _note_nums(m.group(1))
    if tn is None: return []
    body = re.sub(r'\b(?:[Ss]ec(?:tion|s?\.)?|[Tt]able|[Ff]ig(?:ure|\.)?|[Aa]ppendix|PR|[Ii]ssue|[Ss]tage|[Ss]tep|[Ll]ine)s?\s+[\d.]+(?:\s*(?:and|to|,)\s*[\d.]+)*', ' ', numnorm(m.group(2)))
    return [num for num in sorted(set(re.findall(r'(?<![\w.,-])\d+(?:\.\d+)?(?![\w-])', body)))
            if (len(num) >= 2 or '.' in num) and not re.search(r'(?<![\d.])' + re.escape(num) + r'(?![\d])', tn)
            and num not in _NUM_OK.get(m.group(1), set())]
new_log = L[len([1 for l in (old_log or '').split('\n') if l.strip()]):] if old_log is not None else []
own_srcs = {x.get('source') for x in new_log if x.get('source')}
for d in list(C.values()) + list(V.values()):
    if not d.live: continue
    o = head(d.path) if d.path in changed else None
    old_lines = set()
    if o is not None:
        secs = {}
        for s_ in ('\n' + o.split('---', 2)[-1].strip('\n')).split('\n## ')[1:]:
            h_, _, r_ = s_.partition('\n'); secs[h_.strip()] = [l for l in r_.split('\n') if l.startswith('- ')]
        old_lines = set(secs.get('Implementations', []) + secs.get('Sources', []))
    cur = d.lines('Implementations') + d.lines('Sources')
    for l in cur:
        miss = line_numbers_missing(l)
        if miss: ((err if (o is not None and l not in old_lines) or (o is None and d.path in added_files) else warn)
                  (d.path, f'number {", ".join(miss)} in a source line is not in its note: {l[:80]}'))
    if o is not None:
        for l in sorted(old_lines - set(cur)):
            m = SRCLINE.match(l)
            if m and m.group(1) not in own_srcs:
                (err if '--agent' in args else warn)(d.path, f'line from {m.group(1)} changed or removed, but no new log line cites that source (other sources\' lines are kept verbatim): {l[:80]}')

# --- extractor and verifier quotes (quote-bound-judgment): checked for the batch named by --batch
if batch:
    import glob as _gl
    for _xf in sorted(_gl.glob(P('extract', batch, '*.json'))):
        try: _xj = json.load(open(_xf))
        except Exception as _e: err(os.path.relpath(_xf, ROOT), f'unparseable extract file: {_e}'); continue
        _xt = note_text(_xj.get('source') or '')
        if _xt is None: err(os.path.relpath(_xf, ROOT), f'source {_xj.get("source")} not found'); continue
        _xn = norm(_xt)
        for _i, _it in enumerate(_xj.get('items') or [], 1):
            if _it.get('quote') and norm(_it['quote']) not in _xn: err(os.path.relpath(_xf, ROOT), f'item {_i}: quote not found verbatim in {_xj.get("source")}: "{_it["quote"][:70]}"')
    _store_txt = None
    for _vf in sorted(_gl.glob(P('review', f'verify-{batch}.jsonl')) + _gl.glob(P('review', f'verify-{batch}.[0-9].jsonl'))):
        for _vl in open(_vf):
            try: _v = json.loads(_vl)
            except ValueError: continue
            _q, _n = _v.get('quote'), _v.get('log_line')
            if not _q or not isinstance(_n, int) or not 0 < _n <= len(L): continue
            _parts = [norm(s) for s in re.split(r'\s*(?:\.\.\.|…)\s*', _q) if len(s.split()) >= 3]
            _src = norm(note_text(L[_n - 1].get('source') or '') or '')
            if all(s in _src for s in _parts): continue
            if _store_txt is None: _store_txt = norm(' '.join(d.text for d in list(C.values()) + list(V.values())) + open(P('log.jsonl')).read())
            if all(s in _src or s in _store_txt for s in _parts): continue
            warn(os.path.relpath(_vf, ROOT), f'log line {_n}: verifier quote not found in the source, the store or the log: "{_q[:70]}"')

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
