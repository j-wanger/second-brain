# showcase.py: lossless curation of long Implementations sections (lint: "N Implementations lines; keep 8 and count the rest").
# The Atlas and readers see the first 8 lines; the rest are kept verbatim but not counted. This puts the 8 most
# informative lines first and adds a "+N more like these" index line after them. No line text changes.
#   ./sb showcase [--dry] [concepts/<slug>.md ...]     (no file: every live idea with more than 9 lines and no "+N more" line)
# Choice of the first 8, deterministic (deterministic-baseline-first): one line per independent source first
# (one repository's older note and study note count once), then by tier: a measured line (it holds a number and is not
# marked unmeasured, inferred or untested) > a bound > a case to avoid > the rest; ties keep the file's order. If the
# chosen 8 push the body over its 250-word cap, the longest chosen lines are swapped for shorter ones of the same tier.
import sys, os, re
sys.path.insert(0, os.path.dirname(__file__)); from store import *
SRC = re.compile(r'- (?:bound: )?((?:notes/items|sources/repos|sources/runs|sources/owner|sources/web)/[\w.-]+\.md)')
def tier(l):
    if l.startswith('- bound:'): return 1
    if re.search(r'\([^()]*\bthe case to avoid\b', l): return 2
    if re.search(r'\d', l.split(': ', 1)[-1]) and not re.search(r'\b(unmeasured|inferred|untested|not measured)\b', l): return 0
    return 3
def src_key(l):
    m = SRC.match(l); s = m.group(1) if m else l
    return same_repo_old_note(s) or s
def choose(lines, k=8):
    order = sorted(range(len(lines)), key=lambda i: (tier(lines[i]), i))
    first, seen = [], set()
    for i in order:  # one per source
        if len(first) < k and src_key(lines[i]) not in seen: first.append(i); seen.add(src_key(lines[i]))
    for i in order:  # fill from repeats if fewer than k sources
        if len(first) < k and i not in first: first.append(i)
    return sorted(first, key=lambda i: (tier(lines[i]), i))
def render(text, impl, first):
    rest = [l for i, l in enumerate(impl) if i not in first]
    paths = []
    for l in rest:
        m = SRC.match(l); p = m.group(1) if m else None
        if p and p not in paths: paths.append(p)
    summary = f'- +{len(rest)} more like these: ' + '; '.join(paths)
    block = [impl[i] for i in first] + [summary] + rest
    head, sep, tail = text.partition('## Implementations\n')
    body_lines = tail.split('\n'); i = 0
    while i < len(body_lines) and (body_lines[i].startswith('- ') or body_lines[i] == ''):
        i += 1
    pre_blank = '\n' if tail.startswith('\n') else ''
    return head + sep + pre_blank + '\n'.join(block) + '\n\n' + '\n'.join(body_lines[i:])
def fix(path, dry=False):
    d = Doc(path); impl = d.lines('Implementations')
    if len(impl) <= 9 or any(l.startswith('- +') for l in impl): return None
    text = open(path).read()
    first = choose(impl)
    new = render(text, impl, first)
    open(path, 'w').write(new)
    tries = 0
    while Doc(path).body_words > 250 and tries < 40:  # swap the longest chosen line for the shortest unchosen of the same tier
        tries += 1
        ch = max(first, key=lambda i: len(impl[i].split()))
        alt = [i for i in range(len(impl)) if i not in first and tier(impl[i]) == tier(impl[ch]) and len(impl[i].split()) < len(impl[ch].split())]
        if not alt: alt = [i for i in range(len(impl)) if i not in first and len(impl[i].split()) < len(impl[ch].split())]
        if not alt: break
        first = sorted([i for i in first if i != ch] + [min(alt, key=lambda i: len(impl[i].split()))], key=lambda i: (tier(impl[i]), i))
        open(path, 'w').write(render(text, impl, first))
    after = Doc(path)
    ok = sorted(after.lines('Implementations')[:8] + after.lines('Implementations')[9:]) == sorted(impl)
    if dry or not ok: open(path, 'w').write(text)
    return {'file': path, 'lines': len(impl), 'sources_in_first_8': len({src_key(impl[i]) for i in first}),
            'measured_in_first_8': sum(tier(impl[i]) == 0 for i in first), 'body_words': after.body_words, 'lossless': ok}
if __name__ == '__main__':
    dry = '--dry' in sys.argv; files = [a for a in sys.argv[1:] if a != '--dry']
    files = [P(f) if not os.path.isabs(f) else f for f in files] or [P(d.path) for d in ideas().values() if d.live]
    out = [r for r in (fix(f, dry) for f in files) if r]
    for r in out: print(f"{os.path.relpath(r['file'], ROOT)}: {r['lines']} lines; first 8 from {r['sources_in_first_8']} sources, {r['measured_in_first_8']} measured; body {r['body_words']}; {'ok' if r['lossless'] else 'NOT LOSSLESS, left unchanged'}")
    print(f'{len(out)} ideas {"checked" if dry else "curated"}')
