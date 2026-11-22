"""Flag added Implementations/evidence lines whose wording is stronger than their source.

A line "- sources/<path>: text" added in concepts/ or evidence/ is checked against
the source item it most likely came from (the "### N." block in the source note with
the highest word overlap) plus the quotes logged for that idea and source. A strong
word in the line (universal quantifier, absolute modal, or an effect verb such as
"prevents") that appears in none of that evidence is flagged.

Usage:
  overstate.py diff A B         check lines added between commits A and B
  overstate.py dev [bA-bB]      score against past verifier verdicts (tuning only)
"""
import sys, os, re, json, subprocess, collections

ROOT = os.environ.get("SB_ROOT") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# word -> regex; each strong form counts as present in evidence if any of its
# accepted equivalents appear there
STRONG = {
    'every': r'\bevery\b|\beach\b|\ball\b',
    'all': r'\ball\b|\bevery\b|\beach\b',
    'always': r'\balways\b|\bevery\b|\bnever\b',
    'never': r'\bnever\b|\bnot\b|\bno\b|\bforbid|\bdon\'?t\b|\bmust not\b|\bignore\b',
    'must never': r'\bnever\b|\bmust not\b|\bforbid|\bdo not\b|\bdon\'?t\b',
    'must': r'\bmust\b|\brequire|\bshall\b|\bmandat|\bblock|\bdeny|\bdenies\b|\bhas to\b|\bfail',
    'none': r'\bnone\b|\bno\b|\bzero\b|\b0\b',
    'cannot': r'\bcannot\b|\bcan\'?t\b|\bunable\b|\bblock|\bden(y|ies)\b|\bnot\b',
    'guarantee': r'\bguarantee',
    'ensures': r'\bensur|\bguarantee',
    'prevents': r'\bprevent|\bstop|\bblock|\bavoid',
    'eliminates': r'\beliminat|\bremov|\b0\b|\bzero\b',
    'removes': r'\bremov|\bdelet|\bdrop|\bstrip|\beliminat',
}
LINE_PATTERNS = {
    'every': r'\bevery\b',
    'all': r'\ball (?:of )?(?:the )?\w+s\b',
    'always': r'\balways\b',
    'must never': r'\bmust never\b',
    'never': r'\bnever\b',
    'must': r'\bmust\b(?! never)',
    'none': r'\bnone\b',
    'cannot': r'\bcannot\b|\bcan\'t\b',
    'guarantee': r'\bguarantee[sd]?\b',
    'ensures': r'\bensures?\b',
    'prevents': r'\bprevents?\b',
    'eliminates': r'\beliminates?\b',
    'removes': r'\bremoves (?:false|all|the risk|errors|failures|drift|noise|hallucinat)',
}
ADDED = re.compile(r'^\+- (sources/[^\s:]+): (.*)$')
WORD = re.compile(r'[a-z0-9]+')
STOP = set('the a an of to and or in on for is are was were be by with as at from that this it its which so than then not no into one each per'.split())


def toks(s):
    return {w for w in WORD.findall(s.lower()) if w not in STOP and len(w) > 2}


_items = {}
def items(src):
    if src in _items:
        return _items[src]
    p = os.path.join(ROOT, src)
    try:
        text = open(p).read()
    except OSError:
        _items[src] = None
        return None
    blocks = re.split(r'\n(?=### )', text)
    blocks = [b for b in blocks if b.startswith('### ')] or [text]
    _items[src] = blocks
    return blocks


def evidence(src, line, quotes=()):
    """Best-matching item block for the line, plus logged quotes."""
    blocks = items(src)
    if blocks is None:
        return None
    lt = toks(line)
    best = max(blocks, key=lambda b: len(lt & toks(b)) / (len(lt) or 1))
    return best + '\n' + '\n'.join(quotes)


def strip_label(text):
    # the trailing claim label "(unmeasured)" etc. is not part of the claim wording
    return re.sub(r'\s*\([^()]*\)\s*$', '', text)


def check(src, text, quotes=()):
    ev = evidence(src, text, quotes)
    if ev is None:
        return []
    claim = strip_label(text).lower()
    evl = ev.lower()
    out = []
    for name, pat in LINE_PATTERNS.items():
        if re.search(pat, claim) and not re.search(STRONG[name], evl):
            out.append(name)
    if 'must never' in out and 'never' in out:
        out.remove('never')
    return out


def added_lines(a, b):
    d = subprocess.run(['git', '-C', ROOT, 'diff', '-U0', f'{a}..{b}', '--', 'concepts', 'evidence'],
                       capture_output=True, text=True, check=True).stdout
    f = None
    for l in d.splitlines():
        if l.startswith('+++ '):
            f = l[6:] if l.startswith('+++ b/') else None
            continue
        m = ADDED.match(l)
        if m and f:
            yield f, m.group(1), m.group(2)


def cmd_diff(a, b):
    n = 0
    for f, src, text in added_lines(a, b):
        hits = check(src, text)
        if hits:
            n += 1
            print(f'warn {f}: stronger than {src}: {", ".join(hits)}: {text[:160]}')
    print(f'{n} lines flagged')


def batch_commits():
    out = subprocess.run(['git', '-C', ROOT, 'log', '--format=%H %s'], capture_output=True, text=True).stdout
    m = {}
    for l in out.splitlines():
        h, s = l.split(' ', 1)
        mm = re.match(r'(b\d+): ingest', s)
        if mm and mm.group(1) not in m:
            m[mm.group(1)] = h
    return m


def cmd_dev(rng=None):
    lo, hi = 1, 10 ** 6
    if rng:
        lo, hi = (int(x.lstrip('b')) for x in rng.split('-'))
    log = [json.loads(l) for l in open(os.path.join(ROOT, 'log.jsonl'))]
    commits = batch_commits()
    stats = collections.Counter()
    words = collections.Counter()
    examples = collections.defaultdict(list)
    for b, h in sorted(commits.items(), key=lambda x: int(x[0][1:])):
        if not lo <= int(b[1:]) <= hi:
            continue
        vf = os.path.join(ROOT, f'review/verify-{b}.jsonl')
        if not os.path.exists(vf):
            continue
        verd = {}
        for l in open(vf):
            try:
                d = json.loads(l)
            except ValueError:
                continue
            if 'log_line' in d:
                verd[d['log_line']] = (d.get('verdict'), d.get('failure'))
        byks = collections.defaultdict(list)
        for i, e in enumerate(log, 1):
            if e.get('batch') == b and e.get('concept'):
                byks[(e['concept'], e.get('source'))].append(i)
        for f, src, text in added_lines(h + '^', h):
            slug = os.path.basename(f)[:-3]
            lines = byks.get((slug, src), [])
            vs = [verd.get(i) for i in lines if verd.get(i)]
            if not vs:
                stats['unmatched'] += 1
                continue
            if any(v[0] == 'wrong' and v[1] in ('wording', 'support') for v in vs):
                cls = 'overreach'
            elif all(v[0] == 'correct' for v in vs):
                cls = 'clean'
            else:
                cls = 'other'
            quotes = [log[i - 1].get('quote') or '' for i in lines]
            hits = check(src, text, quotes)
            stats[cls] += 1
            if hits:
                stats[cls + '_flag'] += 1
                for w in hits:
                    words[(cls, w)] += 1
                if len(examples[cls]) < 400:
                    examples[cls].append((b, slug, hits, text[:200]))
    for cls in ('clean', 'overreach', 'other'):
        n, k = stats[cls], stats[cls + '_flag']
        print(f'{cls}: {k}/{n} flagged ({k / n:.3f})' if n else f'{cls}: 0')
    print('unmatched', stats['unmatched'])
    for (cls, w), k in sorted(words.items()):
        print(f'  {cls:9} {w:12} {k}')
    json.dump(examples, open(os.path.join(os.environ.get('TMPDIR', '/tmp'), 'overstate-dev.json'), 'w'), indent=1)


if __name__ == '__main__':
    if len(sys.argv) >= 4 and sys.argv[1] == 'diff':
        cmd_diff(sys.argv[2], sys.argv[3])
    elif len(sys.argv) >= 2 and sys.argv[1] == 'dev':
        cmd_dev(sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        print(__doc__)
        sys.exit(2)
