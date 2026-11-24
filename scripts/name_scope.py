# name_scope.py: flag findings whose short name drops a qualifier their statement keeps.
# The commonest verifier "wrong" on web batches (b183-b189): the name drops "self-reported", "for certain task
# types", "reviewers who ...", a hedge ("can", "often") or a sample qualifier, or adds an absolute the statement lacks.
#   python3 scripts/name_scope.py [files...]        check evidence files (default: all findings)
#   python3 scripts/name_scope.py --measure         score against verifier verdicts (review/verify-b*.jsonl)
import re, sys, os, json, glob, subprocess
CLASSES = {
    'hedge': r"\b(can|could|may|might|often|sometimes|usually|tend(?:s|ed)?|partly|partially|largely|mostly|some|many|much of|not always|in part)\b",
    'self-report': r"\b(self-report(?:ed)?|reported|perceived|felt|said|rated|believed|estimated)\b",
    'simulated': r"\b(simulat\w*|synthetic|toy|mock)\b",
    'sample': r"\b(n\s*=\s*\d+|one run|single (?:run|study|team|repo|deployment)|pilot|small|participants?|\d+ (?:people|users|developers|testers|participants|runs|tasks|trials))\b",
    'who': r"\b(?:\w+s) who\b",
    'subset': r"\b(only|certain|for some|in some|on some|subset|specific)\b",
    'vendor': r"\b(vendor|own study|internal)\b",
}
ABS = r"\b(all|always|never|no one|none|every|any|entirely|completely|eliminat\w+|guarantee\w*)\b"

def fm(text):
    m = re.match(r'---\n(.*?)\n---\n(.*)', text, re.S)
    if not m: return None, None, None
    head, body = m.group(1), m.group(2)
    name = (re.search(r'^name:\s*(.*)$', head, re.M) or [None, ''])[1].strip().strip('"\'')
    kind = (re.search(r'^kind:\s*(\S+)', head, re.M) or [None, ''])[1]
    stmt = body.split('\n## ')[0].strip()
    return name, kind, stmt

def flags(name, stmt):
    n, s = name.lower(), stmt.lower(); out = []
    for c, rx in CLASSES.items():
        if re.search(rx, s) and not re.search(rx, n): out.append(c)
    a = set(re.findall(ABS, n)) - set(re.findall(ABS, s))
    if a: out.append('absolute:' + ','.join(sorted(a)))
    return out

def check(files):
    bad = 0
    for f in files:
        name, kind, stmt = fm(open(f).read())
        if kind != 'finding' or not name: continue
        fl = flags(name, stmt)
        if fl: bad += 1; print(f'{f}: name drops {", ".join(fl)}\n  name: {name}')
    print(f'name_scope: {bad} flagged of {len(files)} files'); return bad

def measure():
    rows = []
    for vf in sorted(glob.glob('review/verify-b*.jsonl')):
        if re.search(r'\.\d\.jsonl$', vf): continue
        for l in open(vf):
            try: v = json.loads(l)
            except Exception: continue
            j = v.get('judged') or {}
            if not j.get('file', '').startswith('evidence/') or v.get('verdict') not in ('correct', 'wrong'): continue
            try: t = subprocess.run(['git', 'show', f"{j['commit']}:{j['file']}"], capture_output=True, text=True).stdout
            except Exception: continue
            name, kind, stmt = fm(t)
            if kind != 'finding' or not name: continue
            pos = v['verdict'] == 'wrong' and v.get('failure') == 'support' and re.search(r'\bname\b', v.get('why', ''), re.I)
            rows.append((v['batch'], bool(pos), v['verdict'] == 'correct', bool(flags(name, stmt))))
    num = lambda b: int(re.sub(r'\D', '', b) or 0)
    for label, sel in (('dev (<b183)', lambda b: num(b) < 183), ('held-out (b183-b189)', lambda b: num(b) >= 183)):
        R = [r for r in rows if sel(r[0])]
        P = [r for r in R if r[1]]; N = [r for r in R if r[2]]
        tp = sum(r[3] for r in P); fp = sum(r[3] for r in N)
        print(f'{label}: name-wrong findings {len(P)}, caught {tp}; correct findings {len(N)}, flagged {fp} '
              f'(recall {tp / max(1, len(P)):.2f}, false-flag rate {fp / max(1, len(N)):.2f})')

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--measure']: measure()
    else: sys.exit(1 if check(a or glob.glob('evidence/*.md')) else 0)
