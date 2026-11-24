"""Access audit for exp-navigation agents: list every path each agent read or searched and flag any outside its allowlist.
Usage: python3 access_audit.py <workflow transcript dir>
Allowed: baseline -> packets/<X>/ only; sb -> packets/<X>/, sb-decisions-index.md, and the store's decisions/, concepts/,
evidence/, hubs/, MAP.md, consumption/agreed.json. A violation voids that run (DESIGN.md).
"""
import glob, json, os, re, sys

D = '/Users/jwang/second-brain/review/runs/exp-navigation'
SB = '/Users/jwang/second-brain'


def allowed(arm, X):
    a = [f'{D}/packets/{X}/']
    if arm == 'sb':
        a += [f'{D}/sb-decisions-index.md', f'{SB}/consumption/agreed.json', f'{SB}/MAP.md'] + [f'{SB}/{d}/' for d in ('decisions', 'concepts', 'evidence', 'hubs')]
    return a


def paths_in(inp):
    out = []
    for k in ('file_path', 'path', 'pattern', 'command', 'glob'):
        v = inp.get(k)
        if isinstance(v, str): out += re.findall(r'(/[^\s\'"`;|&<>()]+)', v) if k == 'command' else [v]
    return out


def main(tdir):
    bad_any = False
    for meta in sorted(glob.glob(os.path.join(tdir, 'agent-*.meta.json'))):
        m = json.load(open(meta)); label = m.get('label') or m.get('description') or ''
        mm = re.search(r'plan ([AB]) (base|sb)', json.dumps(m))
        if not mm: continue
        X, arm = mm.groups(); ok = allowed(arm, X); reads, bad, tools = [], [], set()
        for line in open(meta.replace('.meta.json', '.jsonl')):
            try: e = json.loads(line)
            except ValueError: continue
            for c in (e.get('message') or {}).get('content') or []:
                if isinstance(c, dict) and c.get('type') == 'tool_use':
                    tools.add(c.get('name'))
                    for p in paths_in(c.get('input') or {}):
                        p = os.path.normpath(os.path.expanduser(p)) + ('/' if p.endswith('/') else '')
                        reads.append(p)
                        if not any(p.startswith(a) or p + '/' == a for a in ok): bad.append(f"{c.get('name')}: {p}")
        bad_any |= bool(bad)
        print(f'plan {X} {arm}: {len(reads)} accesses, tools {sorted(tools)}, violations {len(bad)}')
        for b in bad[:20]: print('   VIOLATION', b)
    sys.exit(1 if bad_any else 0)


if __name__ == '__main__':
    main(sys.argv[1])
