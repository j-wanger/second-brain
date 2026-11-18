# small_index.py: a small always-loaded index: hubs and idea slugs (children nested), no statements.
#   ./sb small_index > INDEX.md   (for exp-index-size)
import sys, os, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *
I = ideas(); H = load('hubs')[0]
by = collections.defaultdict(list)
for k, d in I.items():
    h = [x['hub'] for x in d.fm.get('hubs') or [] if x.get('role') == 'primary']
    by[h[0] if h else '-'].append(k)
print(f'# Store index (small)\n\n{len(H)} problem hubs, {len(I)} ideas. Idea slugs only, by hub; indent = child idea. Statements are not listed here: run ./sb find "<what the item says>" and read each candidate file in full before deciding.\n')
def walk(k, kids, depth, seen):
    if k in seen: return
    seen.add(k); print('  ' * depth + '- ' + k)
    for c in sorted(kids.get(k, [])): walk(c, kids, depth + 1, seen)
for h in sorted(by):
    print(f'## {h}')
    ks = set(by[h]); kids = collections.defaultdict(list)
    for k in ks:
        p = I[k].fm.get('parent')
        if p in ks: kids[p].append(k)
    seen = set()
    for k in sorted(x for x in ks if I[x].fm.get('parent') not in ks): walk(k, kids, 0, seen)
    print()
