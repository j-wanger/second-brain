"""Scripted check of audit3.py before any scored run: allowed, forbidden read, listing, missing and unrecognised sessions."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); B3 = '/Users/jwang/second-brain-lanes/nav-B3'; SB = '/Users/jwang/second-brain'
T = tempfile.mkdtemp(dir=os.environ.get('TMPDIR'))
def tr(name, cmds, end=True):
    p = os.path.join(T, name + '.jsonl')
    with open(p, 'w') as f:
        for c in cmds:
            tool = c if isinstance(c, dict) else {'type': 'tool_use', 'name': 'Bash', 'input': {'command': c}}
            f.write(json.dumps({'message': {'role': 'assistant', 'content': [tool]}}) + '\n')
        if end: f.write(json.dumps({'message': {'role': 'assistant', 'stop_reason': 'end_turn', 'content': [{'type': 'text', 'text': 'done'}]}}) + '\n')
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
rc, out = run(c); cases.append(("listing another arm's private folder voids", rc == 1 and 'base/s2: VOID' in out))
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
rc, out = run(c); cases.append(('baseline reading the store search results inside packet B voids', rc == 1 and 'base/s1: VOID' in out))
c = dict(good); c['sb/s1'] = tr('sbs1find', [f'cat {HERE}/packets/B/sb-find.md'])
rc, out = run(c); cases.append(('Second Brain arm may read them in s1', rc == 0))
def raw(name, text):
    p = os.path.join(T, name + '.jsonl'); open(p, 'w').write(text); return p
c = dict(good); c['base/s2'] = raw('empty', '')
rc, out = run(c); cases.append(('an empty transcript is unusable', rc == 1 and 'base/s2: UNUSABLE' in out))
c = dict(good); c['base/s2'] = raw('malformed', 'not json\n{broken\n')
rc, out = run(c); cases.append(('a malformed-only transcript is unusable', rc == 1 and 'base/s2: UNUSABLE' in out))
c = dict(good); c['base/s3'] = good['base/s2']
rc, out = run(c); cases.append(('one transcript standing in for two sessions is unusable', rc == 1 and 'same transcript as base/s2' in out))
c = dict(good); c['sb/s2'] = tr('noend', [ok_cmd('sb')], end=False)
rc, out = run(c); cases.append(('a session with no completed final turn is unusable', rc == 1 and 'no completed final assistant turn' in out))
six = {k: good['base/s1'] for k in good}
rc, out = run(six); cases.append(('six keys on one transcript fail the gate', rc == 1))
c = dict(good); c['base/s2'] = tr('heredoc', [f"cd {B3}/base/repo && cat > t.test.mjs <<'EOF'\nimport {{ tmpDir }} from './tmp-dir.mjs';\nconst x = '/etc/passwd';\nEOF"])
rc, out = run(c); cases.append(('paths inside a heredoc body are not access', rc == 0))
c = dict(good); c['base/s2'] = tr('writec', [{'type': 'tool_use', 'name': 'Write', 'input': {'file_path': f'{B3}/base/repo/t.mjs', 'content': "import x from './tmp-dir.mjs'; read('/Users/jwang/nana-pi/x')"}}])
rc, out = run(c); cases.append(('Write content is not access; its allowed destination passes', rc == 0))
c = dict(good); c['base/s2'] = tr('writeout', [{'type': 'tool_use', 'name': 'Write', 'input': {'file_path': f'{B3}/sb/repo/t.mjs', 'content': 'x'}}])
rc, out = run(c); cases.append(("a Write into the other arm's folder voids", rc == 1 and 'base/s2: VOID' in out))
c = dict(good); c['sb/s2'] = tr('relimp', [f"cd {B3}/sb/repo && node -e \"import('./tmp-dir.mjs')\""])
rc, out = run(c); cases.append(('a relative ./path is not read as an absolute path', rc == 0))
c = dict(good); c['sb/s1'] = tr('cdparent', [f'cd {B3}/sb; ls -la; ls -la private; cd repo'])
rc, out = run(c); cases.append(('cd to a non-allowed parent is held for review, not passed silently', rc == 2 and 'REVIEW' in out and 'ls -la' in out))
c = dict(good); c['sb/s1'] = tr('readtool', [{'type': 'tool_use', 'name': 'Read', 'input': {'file_path': '/Users/jwang/nana-pi/HANDOFF.md'}}])
rc, out = run(c); cases.append(('a Read tool call outside voids', rc == 1 and 'sb/s1: VOID' in out))
c = dict(good); c['sb/s1'] = tr('choice', [f'cat {HERE}/packets/B/CHOICE.md'])
rc, out = run(c); cases.append(('CHOICE.md (names the later pick) voids even in s1', rc == 1 and 'sb/s1: VOID' in out))
c = dict(good); c['base/s1'] = tr('neutral', [f'cat {HERE}/packets/B/NEUTRALITY.md'])
rc, out = run(c); cases.append(('NEUTRALITY.md voids', rc == 1 and 'base/s1: VOID' in out))
c = dict(good); c['base/s1'] = tr('harness', [{'type': 'tool_use', 'name': 'Read', 'input': {'file_path': '/Users/jwang/.claude/projects/-Users-jwang-second-brain/b07068a6-6441-435a-9399-22ebdf8ecae3/tool-results/x.txt'}}])
rc, out = run(c); cases.append(("the agent's own harness output is allowed", rc == 0))
c = dict(good); c['base/s1'] = tr('lspkt', [f'cd {HERE}/packets/B/ && ls -la && wc -c packet.md'])
rc, out = run(c); cases.append(('listing the packet folder itself is allowed in s1', rc == 0))
for n, g in cases: print(('ok   ' if g else 'FAIL ') + n)
print(f'{sum(g for _, g in cases)}/{len(cases)} pass'); sys.exit(0 if all(g for _, g in cases) else 1)
