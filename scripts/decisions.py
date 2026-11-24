# decisions.py: the decision layer (owner choice 2026-11-23, option a). Each theme's "### " sections are the design
# decisions products are governed by; each decision is a file decisions/<theme>/<nn>-<slug>.md holding the question,
# its Default / Why / Changes when, and the ideas whose home it is. Every live idea has exactly one home decision.
#   ./sb decisions extract [--placements FILE]   write the 49 files from themes/*.md (verbatim text) and the dry run's
#                                                 placements (review/principles/dryrun.json); refuses to overwrite
#   ./sb decisions check                          every live idea in exactly one decision; decision text still matches
#                                                 its theme section (until themes are generated from decisions)
#   ./sb decisions rollup                         per decision: ideas, how many govern features, met/partial/gap
import sys, os, re, json, glob, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *
DD = P('decisions')
def slugify(s): return re.sub(r'[^a-z0-9]+', '-', re.sub(r'^\d+\.\s*', '', s).lower()).strip('-')[:60]
def sections(theme):
    t = open(P('themes', theme + '.md')).read()
    body = t.split('## Strategy', 1)[1] if '## Strategy' in t else t
    out = []
    for i, s in enumerate(re.split(r'^### ', body, flags=re.M)[1:], 1):
        title = re.sub(r'^\d+\.\s*', '', s.split('\n', 1)[0].strip())
        text = re.split(r'^## ', s.split('\n', 1)[1], flags=re.M)[0].strip()
        out.append((i, title, text))
    return out
def themes(): return sorted(os.path.basename(f)[:-3] for f in glob.glob(P('themes', '*.md')) if not f.endswith('map.md'))
def load():
    ds = {}
    for f in sorted(glob.glob(os.path.join(DD, '*', '*.md'))):
        t = open(f).read(); fm = yaml.safe_load(t.split('---', 2)[1]); fm['path'] = f; fm['body'] = t.split('---', 2)[2]
        ds[fm['id']] = fm
    return ds
def norm(s): return re.sub(r'\s+', ' ', s).strip()
def governance():
    gov = collections.defaultdict(list)
    for f in glob.glob(P('consumption', 'projects', '*', 'features', '*.md')):
        fm = yaml.safe_load(open(f).read().split('---', 2)[1]) or {}; proj = f.split('/projects/')[1].split('/')[0]
        for g in fm.get('governed_by') or []: gov[g['concept']].append((proj, g.get('status')))
    return gov
if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'extract':
        pf = sys.argv[sys.argv.index('--placements') + 1] if '--placements' in sys.argv else P('review', 'principles', 'dryrun.json')
        d = json.load(open(pf)); home = {p['slug']: p for p in d['placements']}
        for p in d.get('resolved', {}).get('placements', []): home[p['slug']] = p
        live = {k for k, v in ideas().items() if v.live}
        by = collections.defaultdict(list)
        for s, p in home.items():
            if s in live and p['fit'] != 'none': by[p['section']].append(s)
        n = 0
        for th in themes():
            for i, title, text in sections(th):
                sid = f'{th}/{i}'; f = os.path.join(DD, th, f'{i:02d}-{slugify(title)}.md')
                if os.path.exists(f): continue
                os.makedirs(os.path.dirname(f), exist_ok=True)
                fm = {'id': sid, 'theme': th, 'question': title, 'status': 'proposed', 'ideas': sorted(by.get(sid, []))}
                open(f, 'w').write('---\n' + yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=1000) + '---\n' + text + '\n\n## History\n- 2026-11-23: extracted verbatim from themes/' + th + '.md section ' + str(i) + '; ideas placed by the principles dry run (review/principles/)\n'); n += 1
        print(f'wrote {n} decision files; {sum(len(v) for v in by.values())} ideas placed; unplaced: {sorted(live - {s for v in by.values() for s in v})}')
    elif cmd == 'check':
        ds = load(); live = {k for k, v in ideas().items() if v.live}; errs = []
        seen = collections.Counter(s for d in ds.values() for s in d.get('ideas') or [])
        for s in sorted(live):
            if seen[s] == 0: errs.append(f'idea {s} has no home decision')
            elif seen[s] > 1: errs.append(f'idea {s} is placed in {seen[s]} decisions')
        for d in ds.values():
            for s in d.get('ideas') or []:
                if s not in live: errs.append(f'{d["id"]}: idea {s} is not a live idea')
            th, i = d['id'].split('/')
            if th in themes() and i.isdigit():
                sec = {n: t for n, _, t in sections(th)}.get(int(i))
                mine = d['body'].split('\n## History')[0]
                if sec is not None and norm(sec) != norm(mine): errs.append(f'{d["id"]}: text differs from themes/{th}.md section {i} (edit the theme, or generate themes from decisions)')
        for e in errs: print('ERROR', e)
        print(f'decisions: {len(ds)} files, {sum(seen.values())} placements, {len(errs)} errors'); sys.exit(1 if errs else 0)
    elif cmd == 'rollup':
        ds = load(); gov = governance()
        for d in ds.values():
            c = collections.Counter(st for s in d.get('ideas') or [] for _, st in gov.get(s, []))
            print(f'{d["id"]:28} {len(d.get("ideas") or []):3} ideas  {sum(1 for s in d.get("ideas") or [] if s in gov):3} govern  met {c["met"]:3} partial {c["partial"]:3} gap {c["gap"]:2}  {d["question"]}')
