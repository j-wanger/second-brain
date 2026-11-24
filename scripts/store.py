# store.py: one parser for the store, used by every tool (lint, index, find, measure, build).
import os, re, json, glob, yaml
ROOT = os.environ.get('SB_ROOT') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = os.path.expanduser('~/na-na-research')
P = lambda *a: os.path.join(ROOT, *a)
REL_TYPES = {'supports', 'contrasts', 'borrows_from', 'overlaps', 'bounds'}
ATTACH_AS = {'evidence+', 'evidence-', 'mixed', 'technique'}  # mixed: one finding that both supports and limits the idea (owner, 2026-11-18)
ACTIONS = {'new', 'refine', 'partial', 'merge', 'parent', 'move', 'none', 'hub', 'attach', 'drop', 'layer', 'hold'}  # hold: no idea covers it yet; logged, not stored  # layer: legacy s1, content moved to consumption layer
PROJECT_WORDS = r'\b(na-na|nana-pi|nana|knowledge-wiki|nanaclaw|Jake)\b'
PERSON_WORDS = r'\b(our|we|us)\b'  # statements only

class Doc:
    def __init__(self, path):
        self.path = os.path.relpath(path, ROOT); self.slug = os.path.basename(path)[:-3]
        self.text = open(path).read()
        parts = self.text.split('---', 2)
        if len(parts) < 3 or parts[0].strip(): raise ValueError('no frontmatter block')
        self.fm = yaml.safe_load(parts[1]) or {}
        body = parts[2].strip('\n')
        self.statement = body.strip().split('\n## ')[0].strip()
        self.sections = {}
        for s in ('\n' + body).split('\n## ')[1:]:
            head, _, rest = s.partition('\n'); self.sections[head.strip()] = [l for l in rest.split('\n') if l.startswith('- ')]
        # Lines past the first 8 Implementations / 6 Sources are kept verbatim but not counted:
        # the Atlas shows the first ones and a count, so the cap never forces rewriting other sources' lines.
        # "+N more" summary lines list other sources and never count either.
        cnt = lambda ls: [l for l in ls if l.startswith('- +')]
        own = lambda ls: [l for l in ls if not l.startswith('- +')]
        im, so = self.lines('Implementations'), self.lines('Sources')
        # "(the case to avoid)" lines record a known failure of the idea; they never count (owner ruling 2026-11-19),
        # so the cap cannot force a counterexample out. The first-8 window counts only the other lines.
        self.avoid_counted = [l for l in im[:8] if re.search(r'\([^()]*\bthe case to avoid\b', l)]  # never counted; the window stays positional
        self.overflow = im[8:] + so[6:] + cnt(im[:8]) + cnt(so[:6])  # counted: the first 8 / 6 by position, minus summary lines
        self.body_words = len(body.split('## History')[0].split()) - sum(len(l.split()) for l in self.overflow + self.avoid_counted)
    @property
    def live(self): return not self.fm.get('status') in ('dropped',) and not self.fm.get('merged_into')
    def lines(self, sec): return self.sections.get(sec, [])
    def sources(self):
        return sorted(set(re.findall(r'(?:notes/items|sources/repos|sources/runs|sources/owner|sources/web)/[\w.-]+\.md', '\n'.join(sum(self.sections.values(), [])))))

def load(kind):
    out, errs = {}, []
    for f in sorted(glob.glob(P(kind, '*.md'))):
        try: d = Doc(f); out[d.slug] = d
        except Exception as e: errs.append((os.path.relpath(f, ROOT), f'unparseable frontmatter: {str(e).splitlines()[0]}'))
    return out, errs

def ideas(): return {k: v for k, v in load('concepts')[0].items() if v.live}
def evidence(): return {k: v for k, v in load('evidence')[0].items() if v.live}
def hubs(): return load('hubs')[0]
def log():
    return [json.loads(l) for l in open(P('log.jsonl')) if l.strip()]
def primary_hub(d):
    for h in d.fm.get('hubs') or []:
        if h.get('role') == 'primary': return h.get('hub')
def also_hubs(d): return [h.get('hub') for h in d.fm.get('hubs') or [] if h.get('role') != 'primary']
def same_repo_old_note(path):
    """For a repo study note sources/repos/<owner>__<repo>.md, the older research note on the same repository, if any."""
    m = re.match(r'sources/repos/(.+)\.md$', path or '')
    if not m: return None
    old = 'notes/items/gh-' + m.group(1).replace('__', '-').lower().replace('_', '-').replace('.', '-') + '.md'
    return old if os.path.exists(os.path.join(NOTES, old)) else None

OWN_RUNS = 'own runs'  # RUNS.md: all own runs together count as one independent source (studies of one system)
def independent_sources(doc):
    """Source identities: an older note and a study note of one repository count once; every sources/runs/ record is 'own runs'."""
    return {OWN_RUNS if s.startswith('sources/runs/') else (same_repo_old_note(s) or s) for s in doc.sources()}

def note_text(path):
    p = P(path) if path.startswith('sources/') else os.path.join(NOTES, path)  # repo study notes live in the store
    return open(p).read() if os.path.exists(p) else None
def norm(s): return re.sub(r'\s+', ' ', re.sub(r'[*_`>]', '', s)).strip().lower()
def proposal_groups(props, dec, statement_of):
    """Pending rewording proposals, one per idea. Proposals for an idea against the same signed text form a group:
    the latest filed wording is the candidate (later batches and fix lanes supersede earlier ones), evidence and reasons
    are merged. A decision on any member settles every member filed before it, and any later member repeating a decided
    wording. dec is keyed by proposal id (or id with @ as __)."""
    D = lambda p: dec.get(p['id']) or dec.get(p['id'].replace('@', '__'))
    by = {}
    for p in props:
        if statement_of(p['concept']) == p['before']: by.setdefault(p['concept'], []).append(p)
    out = []
    for c, ps in by.items():
        last = max((i for i, p in enumerate(ps) if D(p)), default=-1)
        settled = {p['after'] for p in ps if D(p)}
        pend = [p for i, p in enumerate(ps) if i > last and p['after'] not in settled]
        if not pend: continue
        g = dict(pend[-1]); ev, why = [], []
        for p in pend:
            ev += [e for e in p.get('evidence') or [] if e not in ev]
            if p['why'] not in why: why.append(p['why'])
        g.update(evidence=ev, why=' | '.join(why), members=[p['id'] for p in pend], variants=len({p['after'] for p in pend}),
                 alts=[a for a in dict.fromkeys(p['after'] for p in pend) if a != g['after']])
        out.append(g)
    return out

def agreed():
    p = P('consumption', 'agreed.json')
    return json.load(open(p)) if os.path.exists(p) else {}

# --- consumption layer: projects and their features
def projects():
    out = {}
    for f in sorted(glob.glob(P('consumption', 'projects', '*', 'project.md'))):
        d = Doc(f); d.slug = os.path.basename(os.path.dirname(f)); out[d.slug] = d
    return out
def features():
    out = {}
    for f in sorted(glob.glob(P('consumption', 'projects', '*', 'features', '*.md'))):
        d = Doc(f); out[d.fm.get('project', '') + '/' + d.slug] = d
    return out
def applies():
    """Legacy applies_to lines: consumption/projects/<p>/applies.md, '- <slug>: <text>'."""
    out = []
    for f in sorted(glob.glob(P('consumption', 'projects', '*', 'applies.md'))):
        p = os.path.basename(os.path.dirname(f))
        for l in open(f):
            m = re.match(r'- ([\w-]+): (.+)', l.strip())
            if m: out.append((p, m.group(1), m.group(2)))
    return out
CODE_EXT = r'\.(py|sh|js|mjs|cjs|ts|test\.mjs|test\.ts)$'
def check_kind(c, repo=None):
    """A governance check is 'code' when it names something that runs: a ./sb or git command, a script in this repo,
    or a code or test file that exists in the project's own repo; otherwise it is the maker's claim."""
    c = (c or '').strip()
    if re.match(r'(\./sb |git |node |npm |uv run )', c): return 'code'
    first = re.split(r'[\s,;]', c, 1)[0]
    if re.search(CODE_EXT, first):
        for base in filter(None, (ROOT, repo)):
            if os.path.exists(os.path.join(base, first)): return 'code'
    return 'none' if c in ('', 'none') else 'claimed'
