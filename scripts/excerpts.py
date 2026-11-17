# excerpts.py: check every excerpt in repo study notes against the cloned file it cites.
#   ./sb excerpts sources/repos/<dir>.md [...]   (no argument: all study notes)
# An item is "### n. kind: text", then one or more blocks of "file: `path`" followed by "> " excerpt lines,
# and for a finding a "limits:" line. Checks: each excerpt appears verbatim (whitespace-normalised) in
# ~/na-na-research/.repos/<dir>/<path>; every number in the heading appears in one of the item's excerpts;
# a finding has a limits: line.
import sys, os, re, glob
sys.path.insert(0, os.path.dirname(__file__)); from store import *
REPOS = os.path.join(NOTES, '.repos')
ws = lambda s: re.sub(r'\s+', ' ', s).strip()
NUM = re.compile(r'(?<![\w.])\d+(?:[.,]\d+)*(?:%|x|X)?')
files = sys.argv[1:] or sorted(glob.glob(P('sources', 'repos', '*.md')))
bad = total = 0
for f in files:
    f = f if os.path.isabs(f) else P(f)
    d = os.path.basename(f)[:-3]; text = open(f).read()
    items = re.split(r'\n### ', '\n' + text.split('## Items', 1)[1])[1:] if '## Items' in text else []
    for it in items:
        total += 1; lines = it.split('\n'); head = lines[0]; short = head[:70]; errs = []
        blocks, cur = [], None
        for l in lines[1:]:
            m = re.match(r'^file:\s*`([^`]+)`', l)
            if m: cur = [m.group(1), []]; blocks.append(cur); continue
            if l.startswith('>') and cur is not None: cur[1].append(l[2:] if l.startswith('> ') else l[1:])
        blocks = [(p, '\n'.join(x)) for p, x in blocks]
        if not blocks or not any(x.strip() for _, x in blocks): errs.append('needs a file: line and a > excerpt')
        texts = []
        for p, ex in blocks:
            src = os.path.normpath(os.path.join(REPOS, d, p))
            if not src.startswith(os.path.join(REPOS, d)) or not os.path.isfile(src): errs.append(f'file {p} not found in the repo'); continue
            if ws(ex) not in ws(open(src, errors='replace').read()): errs.append(f'excerpt not found verbatim in {p}')
            texts.append(ws(ex))
        body = re.sub(r'^\d+\.\s*\w+:\s*', '', head)
        for n in NUM.findall(body):
            if len(n.rstrip('%xX')) < 2 and '.' not in n: continue
            if not any(re.search(r'(?<![\d.])' + re.escape(n.rstrip('%xX')) + r'(?![\d])', t) for t in texts): errs.append(f'number {n} is in the heading but in none of the excerpts')
        if re.match(r'^\d+\.\s*finding', head) and not re.search(r'^limits:', it, re.M): errs.append('a finding needs a limits: line')
        if errs: bad += 1; print(f'FAIL {d}: item "{short}": ' + '; '.join(errs))
print(f'excerpts: {total - bad}/{total} items pass in {len(files)} notes'); sys.exit(1 if bad else 0)
