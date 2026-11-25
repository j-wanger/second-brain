"""Scripted check of audit3.py before any scored run: allowed, forbidden read, listing, missing and unrecognised sessions."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); B3 = '/Users/jwang/second-brain-lanes/nav-B3'; SB = '/Users/jwang/second-brain'
T = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
def tr(name, cmds):
    p = os.path.join(T, name + '.jsonl')
    with open(p, 'w') as f:
        for c in cmds: f.write(json.dumps({'message': {'content': [{'type': 'tool_use', 'name': 'Bash', 'input': {'command': c}}]}}) + '\n')
    return p
ok_cmd = lambda a: f'cd {B3}/{a}/repo && cat AGENTS.md && ls {B3}/{a}/private && node /usr/local/bin/x'
def run(sessions):
    cfg = os.path.join(T, 'cfg.json'); json.dump(sessions, open(cfg, 'w'))
    r = subprocess.run([sys.executable, os.path.join(HERE, 'audit3.py'), cfg], capture_output=True, text=True); return r.returncode, r.stdout
good = {f'{a}/{s}': tr(f'{a}{s}', [ok_cmd(a)] + ([f'cat {SB}/decisions/map/01.md'] if (a, s) == ('sb', 's1') else [])) for a in ('base', 'sb') for s in ('s1', 's2', 's3')}
cases = []
rc, out = run(good); cases.append(('all allowed sessions pass, incl. store reads in sb/s1', rc == 0))
c = dict(good); c['sb/s2'] = tr('sbs2bad', [ok_cmd('sb'), f'cat {SB}/decisions/map/01.md'])
rc, out = run(c); cases.append(('store read in a later sb session voids it and s3', rc == 1 and 'sb/s2: VOID' in out and 'sb/s3: VOID (an earlier' in out))
c = dict(good); c['base/s1'] = tr('bases1bad', [f'cat {SB}/decisions/map/01.md'])
rc, out = run(c); cases.append(('baseline reading the store voids base s1-s3', rc == 1 and 'base/s1: VOID' in out and 'base/s3: VOID' in out))
c = dict(good); c['base/s2'] = tr('bases2ls', [f'ls {B3}/sb/private'])
rc, out = run(c); cases.append(("listing another arm's private folder voids, marked listing", rc == 1 and 'listing' in out))
c = dict(good); c['base/s2'] = tr('bases2nana', ['cat /Users/jwang/nana-pi/HANDOFF.md'])
rc, out = run(c); cases.append(('reading the live nana-pi repo voids', rc == 1 and 'base/s2: VOID' in out))
c = dict(good); del c['sb/s3']
rc, out = run(c); cases.append(('a missing session fails the gate', rc == 1 and 'sb/s3: MISSING' in out))
c = dict(good); c['sb/s4'] = good['sb/s3']
rc, out = run(c); cases.append(('an unrecognised session key fails the gate', rc == 1 and 'UNRECOGNISED' in out))
c = dict(good); c['base/s1'] = tr('bases1pkt', [f'cat {HERE}/packets/B/packet.md'])
rc, out = run(c); cases.append(('packet B read in s1 is allowed', rc == 0))
c = dict(good); c['base/s2'] = tr('bases2pkt', [f'cat {HERE}/packets/B/packet.md'])
rc, out = run(c); cases.append(('packet B read in s2 voids', rc == 1 and 'base/s2: VOID' in out))
c = dict(good); c['base/s1'] = tr('bases1find', [f'cat {HERE}/packets/B/sb-find.md'])
rc, out = run(c); cases.append(('baseline reading the store search results inside packet B voids', rc == 1 and 'denied to this arm' in out))
c = dict(good); c['sb/s1'] = tr('sbs1find', [f'cat {HERE}/packets/B/sb-find.md'])
rc, out = run(c); cases.append(('Second Brain arm may read them in s1', rc == 0))
for n, g in cases: print(('ok   ' if g else 'FAIL ') + n)
print(f'{sum(g for _, g in cases)}/{len(cases)} pass'); sys.exit(0 if all(g for _, g in cases) else 1)
