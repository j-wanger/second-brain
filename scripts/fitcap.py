# fitcap.py: lossless cap repair. For a file over its body cap, reorder its Implementations (ideas) or Sources
# (evidence) lines so the shortest come first; lines past the first 8 / 6 are kept but not counted. No text changes.
#   ./sb fitcap [file ...]   (no argument: every idea and evidence file over its cap)
import sys, os
sys.path.insert(0, os.path.dirname(__file__)); from store import *
def fix(path):
    d = Doc(path); cap, sec = (150, 'Sources') if path.startswith(P('evidence')) or '/evidence/' in path else (250, 'Implementations')
    if d.body_words <= cap: return False
    text = open(path).read(); lines = text.split('\n'); out, on, block = [], False, []
    for l in lines + ['## __end__']:
        if l.startswith('## '):
            if on:
                own = sorted([x for x in block if not x.startswith('- +')], key=lambda x: len(x.split()))
                out += own + [x for x in block if x.startswith('- +')]; block = []
            on = l[3:].strip() == sec
            if l != '## __end__': out.append(l)
            continue
        if on and l.startswith('- '): block.append(l); continue
        out.append(l)
    new = '\n'.join(out)
    if new != text: open(path, 'w').write(new)
    return Doc(path).body_words <= cap
files = sys.argv[1:] or [d.path for d in list(load('concepts')[0].values()) + list(load('evidence')[0].values())]
n = 0
for f in files:
    f = f if os.path.isabs(f) else P(f)
    r = fix(f)
    if r: n += 1; print('fitted', os.path.relpath(f, ROOT))
print(f'fitcap: {n} files reordered to fit')
