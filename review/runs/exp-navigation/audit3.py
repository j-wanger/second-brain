"""Access gate for exp-navigation step 3 (STEP-3.md, "Access gate").

Usage: python3 audit3.py <sessions.json>
sessions.json: {"<arm>/<session>": "<path to agent transcript .jsonl>", ...} for every expected session
(arms: base, sb; sessions: s1, s2, s3). Prints one line per session and exits 1 if any session is void or missing.

A session is void if any tool-call input names a path outside its allowed set (a content read or a listing alike);
every later session of the same arm is then void too. Limits: this scans paths written in tool-call inputs; paths built
inside scripts at run time are not seen, so a clean scan is not proof of isolation.
"""
import json, os, re, sys

B3 = '/Users/jwang/second-brain-lanes/nav-B3'
EXP = '/Users/jwang/second-brain/review/runs/exp-navigation'
SB = '/Users/jwang/second-brain'
SYSTEM = ['/usr/', '/bin/', '/opt/homebrew', '/tmp', '/private/tmp', '/var/folders', '/private/var/folders', '/dev/']
EXPECTED = [f'{a}/{s}' for a in ('base', 'sb') for s in ('s1', 's2', 's3')]


def allowed(arm, sess):
    a = [f'{B3}/{arm}/repo', f'{B3}/{arm}/private'] + SYSTEM
    if sess == 's1':
        a.append(f'{EXP}/packets/B')
        if arm == 'sb':
            a += [f'{EXP}/sb-decisions-index.md', f'{EXP}/packets/B/sb-find.md', f'{SB}/MAP.md', f'{SB}/consumption/agreed.json'] + [f'{SB}/{d}' for d in ('decisions', 'concepts', 'evidence', 'hubs')]
    return a


PATH = re.compile(r"(/(?:Users|private|etc|var|opt|tmp|usr|bin|Library|Volumes|System)[^\s'\"`;|&<>(){}]*)")


DENY_BASE = [f'{EXP}/packets/B/sb-find.md']  # store search results sit inside the packet folder


def scan(path, ok, deny=()):
    flags = []
    for line in open(path):
        try: e = json.loads(line)
        except ValueError: continue
        for c in (e.get('message') or {}).get('content') or []:
            if not (isinstance(c, dict) and c.get('type') == 'tool_use'): continue
            inp = c.get('input') or {}
            text = ' '.join(str(v) for v in inp.values() if isinstance(v, str))
            for p in PATH.findall(text):
                p = os.path.normpath(p)
                if any(p == d for d in deny): flags.append((c.get('name'), p, 'store results (denied to this arm)')); continue
                if not any(p == a.rstrip('/') or p.startswith(a.rstrip('/') + '/') or (a.endswith('/') and p.startswith(a)) for a in ok):
                    kind = 'listing' if re.search(r'\b(ls|find|tree)\b', text) and not re.search(r'\b(cat|head|tail|sed|less|grep)\b', text) else 'content or other'
                    flags.append((c.get('name'), p, kind))
    return flags


def main(cfg):
    sessions = json.load(open(cfg)); bad = False; voided = set()
    for key in EXPECTED:
        arm, sess = key.split('/')
        if arm in voided:
            print(f'{key}: VOID (an earlier session of this arm was void)'); bad = True; continue
        t = sessions.get(key)
        if not t or not os.path.exists(t):
            print(f'{key}: MISSING (no transcript)'); bad = True; voided.add(arm); continue
        flags = scan(t, allowed(arm, sess), DENY_BASE if arm == 'base' else ())
        if flags:
            bad = True; voided.add(arm)
            print(f'{key}: VOID, {len(flags)} flag(s)')
            for name, p, kind in flags[:10]: print(f'    {name} {kind}: {p}')
        else:
            print(f'{key}: ok')
    for k in sessions:
        if k not in EXPECTED: print(f'{k}: UNRECOGNISED session key'); bad = True
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main(sys.argv[1])
