# excerpts.py: check every excerpt in repo study notes against the cloned file it cites.
#   ./sb excerpts sources/repos/<dir>.md [...]   (no argument: all study notes)
# An item is "### n. kind: text", then "file: `path`", then "> " excerpt lines. The excerpt must appear verbatim
# (whitespace-normalised) in ~/na-na-research/.repos/<dir>/<path>.
import sys, os, re, glob
sys.path.insert(0, os.path.dirname(__file__)); from store import *
REPOS = os.path.join(NOTES, '.repos')
ws = lambda s: re.sub(r'\s+', ' ', s).strip()
files = sys.argv[1:] or sorted(glob.glob(P('sources', 'repos', '*.md')))
bad = total = 0
for f in files:
    f = f if os.path.isabs(f) else P(f)
    d = os.path.basename(f)[:-3]; text = open(f).read()
    items = re.split(r'\n### ', '\n' + text.split('## Items', 1)[1]) [1:] if '## Items' in text else []
    for it in items:
        total += 1
        head = it.split('\n', 1)[0][:70]
        m = re.search(r'^file:\s*`([^`]+)`', it, re.M)
        ex = '\n'.join(l[2:] if l.startswith('> ') else l[1:] for l in it.split('\n') if l.startswith('>'))
        if not m or not ex.strip(): bad += 1; print(f'FAIL {d}: item "{head}": needs a file: line and a > excerpt'); continue
        src = os.path.normpath(os.path.join(REPOS, d, m.group(1)))
        if not src.startswith(os.path.join(REPOS, d)) or not os.path.isfile(src): bad += 1; print(f'FAIL {d}: item "{head}": file {m.group(1)} not found in the repo'); continue
        if ws(ex) not in ws(open(src, errors='replace').read()): bad += 1; print(f'FAIL {d}: item "{head}": excerpt not found verbatim in {m.group(1)}')
print(f'excerpts: {total - bad}/{total} verified in {len(files)} notes'); sys.exit(1 if bad else 0)
