"""Precompute retrieval for exp-end-to-end arms A (store) and B (raw notes), per DESIGN amendments 1-2.

Usage: python3 retrieve.py <task-hash>...   (writes tasks/<hash>/retrieval-A.md and retrieval-B.md)
Both arms get 20 files. Any file naming the task's source file (basename) or a rare answer keyword
(found in fewer than 5 corpus files) is dropped before ranking, the same rule for both arms.
"""
import json, math, os, re, subprocess, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
SB = HERE.parents[2]
NOTES = [Path.home() / 'na-na-research/notes', SB / 'sources']
STORE = [SB / d for d in ('concepts', 'evidence', 'decisions', 'hubs')]
STOP = set('about after again against based before being below between could doing during every first having other should their there these those through under until where which while would review design concrete defects important mechanism wrong function return const string number object value false true null undefined async await import export default'.split())


def corpus(roots):
    out = {}
    for r in roots:
        for p in r.rglob('*.md'):
            try: out[p] = p.read_text(errors='ignore')
            except OSError: pass
    return out


def terms(text, n=25):
    words = re.findall(r'[A-Za-z][A-Za-z0-9_-]{4,}', text)
    c = Counter(w.lower() for w in words if w.lower() not in STOP)
    return [w for w, _ in c.most_common(n)]


def banned(task, docs):
    a = json.loads((task / 'answer.json').read_text())
    bad = [os.path.basename(f) for f in a.get('files', [])]
    for k in a.get('keywords', []):
        if sum(k in t for t in docs.values()) < 5: bad.append(k)
    return [b for b in bad if b]


def drop(docs, bad):
    return {p: t for p, t in docs.items() if not any(b in t for b in bad)}


def arm_b(task, brief, notes):
    docs = drop(notes, banned(task, notes)); low = {p: t.lower() for p, t in docs.items()}
    q = terms(brief); N = len(low)
    idf = {w: math.log(1 + N / (1 + sum(w in t for t in low.values()))) for w in q}
    score = {p: sum(idf[w] for w in q if w in t) for p, t in low.items()}
    top = sorted(score, key=score.get, reverse=True)[:20]
    return ['%.1f %s' % (score[p], p) for p in top], len(notes) - len(docs)


def arm_a(task, brief, store):
    prose = brief.split('Review the design')[0]
    out = subprocess.run([str(SB / 'sb'), 'find', ' '.join(prose.split())[:600]], cwd=SB, capture_output=True, text=True).stdout
    bad = banned(task, store); kept = []; dropped = 0
    for line in out.splitlines():
        m = re.match(r'\s*([\d.]+)\s+([a-z0-9-]+):', line)
        if not m: continue
        slug = m.group(2); f = next((SB / d / (slug + '.md') for d in ('concepts', 'evidence') if (SB / d / (slug + '.md')).exists()), None)
        if f and any(b in store.get(f, '') for b in bad): dropped += 1; continue
        if f and str(f) not in kept: kept.append(str(f))
        if len(kept) == 20: break
    return kept, dropped


def main():
    notes, store = corpus(NOTES), corpus(STORE)
    for h in sys.argv[1:]:
        task = HERE / 'tasks' / h; brief = (task / 'brief.md').read_text()
        b, bd = arm_b(task, brief, notes); a, ad = arm_a(task, brief, store)
        (task / 'retrieval-B.md').write_text('# Search results (raw notes), best first\n' + '\n'.join(x.split(' ', 1)[1] for x in b) + '\n')
        (task / 'retrieval-A.md').write_text('# Search results (store), best first\nAlso readable: decisions/<theme>/*.md, MAP.md, INDEX.md\n' + '\n'.join(a) + '\n')
        print(h, 'A', len(a), 'dropped', ad, '| B', len(b), 'dropped', bd)


if __name__ == '__main__':
    main()
