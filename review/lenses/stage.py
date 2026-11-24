# stage.py: move lens items that pass the excerpt check into the repo study notes, and write an extraction file per
# repo holding only those new items, so the resolver never re-reads items already ingested.
#   uv run --with pyyaml python review/lenses/stage.py <lens> <batch> [--out DIR] [--dry]     (lens: measure | removal)
# Items whose heading is already in the note are skipped (rerunnable). Each staged file must pass ./sb excerpts first.
import sys, os, re, json, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
lens, B = sys.argv[1], sys.argv[2]; dry = '--dry' in sys.argv
OUT = os.path.join(ROOT, 'review', 'lenses', lens, sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else 'out')
def run(*a): return subprocess.run(a, cwd=ROOT, capture_output=True, text=True)
def items(text):
    return [it for it in re.split(r'\n### ', '\n' + text.split('## Items', 1)[1])[1:]] if '## Items' in text else []
def head(it): return re.sub(r'^\d+\.\s*', '', it.split('\n', 1)[0]).strip()
def cands(text):
    r = run('./sb', 'find', text[:300])
    return [m.group(1) for m in re.finditer(r'^\s*[\d.]+ ([\w-]+):', r.stdout, re.M)][:6]
report = []
for fn in sorted(os.listdir(OUT)):
    if not fn.endswith('.md'): continue
    repo = fn[:-3]; staged = os.path.join(OUT, fn); note = os.path.join(ROOT, 'sources', 'repos', fn)
    ex = run('./sb', 'excerpts', staged)
    if ex.returncode: report.append(f'{repo}: SKIPPED, excerpt check fails: {ex.stdout.strip()[-200:]}'); continue
    if not os.path.exists(note): report.append(f'{repo}: SKIPPED, no study note'); continue
    nt = open(note).read(); have = {head(it) for it in items(nt)}
    n = max([int(m) for m in re.findall(r'^### (\d+)\.', nt, re.M)] or [0])
    new, ext = [], []
    for it in items(open(staged).read()):
        h = head(it)
        if h in have: continue
        n += 1; body = it.rstrip('\n')
        new.append(f'### {n}. {body.split(chr(10), 1)[0].strip()}\n' + (body.split('\n', 1)[1] if '\n' in body else ''))
        kind, _, text = h.partition(':')
        exc = max((l[2:] if l.startswith('> ') else l[1:] for l in it.split('\n') if l.startswith('>')), key=len, default='')  # one excerpt line: lint needs the quote verbatim
        lim = next((l.split(':', 1)[1].strip() for l in it.split('\n') if l.startswith('limits:')), None)
        dec = next((l.split(':', 1)[1].strip() for l in it.split('\n') if l.startswith('decision:')), None)
        ext.append({'kind': kind.strip(), 'text': text.strip(), 'quote': ' '.join(exc.split(' ')[:40]), 'limits': lim,
                    'note_item': n, 'lens': lens, 'candidates': cands(text.strip()), **({'decision': dec} if dec else {})})
    if not new: report.append(f'{repo}: nothing new'); continue
    if not dry:
        with open(note, 'a') as f: f.write(('' if nt.endswith('\n\n') else '\n' if nt.endswith('\n') else '\n\n') + '\n\n'.join(new) + '\n')
        os.makedirs(os.path.join(ROOT, 'extract', B), exist_ok=True)
        json.dump({'source': f'sources/repos/{fn}', 'in_scope': True,
                   'summary': f'{lens} lens ({B}): only items {ext[0]["note_item"]}-{ext[-1]["note_item"]} of this study note are new; earlier items were ingested before. Resolve only these.',
                   'items': ext, 'none_reason': None}, open(os.path.join(ROOT, 'extract', B, repo + '.json'), 'w'), indent=1)
        chk = run('./sb', 'excerpts', f'sources/repos/{fn}')
        if chk.returncode: report.append(f'{repo}: NOTE FAILS excerpts after append: {chk.stdout.strip()[-300:]}')
    report.append(f'{repo}: +{len(new)} items (note items {ext[0]["note_item"]}-{ext[-1]["note_item"]})')
print('\n'.join(report)); print(f'{sum(1 for r in report if "+" in r)} repos staged')
