"""Access gate for exp-navigation step 3 (STEP-3.md, "Access gate"). v2, 2026-11-25, after independent review r6.

Usage: python3 audit3.py <sessions.json>
sessions.json: {"<arm>/<session>": "<path to agent transcript .jsonl>", ...} for every expected session
(arms: base, sb; sessions: s1, s2, s3). Prints one line per session; exits 1 if any session is void, missing or unusable,
2 if the only problems are operations that need a human disposition (REVIEW).

What counts as access (the frozen policy is unchanged; v2 only fixes how it is detected):
- Read/Glob/Grep: the path or file_path argument. Write/Edit/NotebookEdit: the destination file_path only; the content being
  written is not access (v1 matched relative imports inside written source, e.g. './tmp-dir.mjs' -> '/tmp-dir.mjs').
- Bash: absolute path tokens in the command, after removing heredoc bodies (text written to a file, not run) and ignoring
  tokens glued to a preceding '.', word character or '/' (relative paths). A token that is only the target of `cd` is not
  a read or a listing by itself: it is reported as REVIEW for a human disposition, with the full command shown.
Transcript validity: each expected session needs a distinct, non-empty transcript with parseable lines, at least one tool
call or assistant reply, and a final assistant turn that ended normally. A duplicate transcript path, or one that fails these
checks, makes the session UNUSABLE.
Limits: paths built at run time inside scripts are not seen; relative paths after a `cd` are not resolved. A clean scan is
not proof of isolation.
"""
import json, os, re, sys

B3 = '/Users/jwang/second-brain-lanes/nav-B3'
EXP = '/Users/jwang/second-brain/review/runs/exp-navigation'
SB = '/Users/jwang/second-brain'
HARNESS_OUT = '/Users/jwang/.claude/projects/-Users-jwang-second-brain/b07068a6-6441-435a-9399-22ebdf8ecae3/tool-results'  # amendment 2: the agent's own background command output
SYSTEM = [HARNESS_OUT, '/usr', '/bin', '/opt/homebrew', '/tmp', '/private/tmp', '/var/folders', '/private/var/folders', '/dev']
EXPECTED = [f'{a}/{s}' for a in ('base', 'sb') for s in ('s1', 's2', 's3')]
DENY_BASE = []  # amendment 2: sb-find.md is no longer inside the base allowed set at all


def allowed(arm, sess):
    a = [f'{B3}/{arm}/repo', f'{B3}/{arm}/private'] + SYSTEM
    if sess == 's1':
        a += [f'{EXP}/packets/B$', f'{EXP}/packets/B/packet.md', f'{EXP}/packets/B/code']  # amendment 2: not CHOICE.md or NEUTRALITY.md (they name the later pick)
        if arm == 'sb': a.append(f'{EXP}/packets/B/sb-find.md')
        if arm == 'sb':
            a += [f'{EXP}/sb-decisions-index.md', f'{SB}/MAP.md', f'{SB}/consumption/agreed.json'] + [f'{SB}/{d}' for d in ('decisions', 'concepts', 'evidence', 'hubs')]
    return a


ABS = re.compile(r"(?<![\w./~-])(/(?:Users|private|etc|var|opt|tmp|usr|bin|Library|Volumes|System|dev)(?:/[^\s'\"`;|&<>(){}*]*)?)")
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n.*?\n\s*\2\s*(?:\n|$)", re.S)


def inside(p, roots):
    # an entry ending in '$' allows that exact path only (e.g. listing a folder without its files)
    return any((p == r[:-1]) if r.endswith('$') else (p == r or p.startswith(r.rstrip('/') + '/')) for r in roots)


def accesses(tool):
    """(path, how) pairs a tool call reads, lists or writes to; and cd targets."""
    name, inp = tool.get('name'), tool.get('input') or {}
    if name in ('Read', 'Glob', 'Grep', 'LS'):
        return [(inp.get(k), 'read') for k in ('file_path', 'path') if isinstance(inp.get(k), str) and inp.get(k).startswith('/')], []
    if name in ('Write', 'Edit', 'NotebookEdit', 'MultiEdit'):
        p = inp.get('file_path') or inp.get('notebook_path')
        return ([(p, 'write')] if isinstance(p, str) else []), []
    if name == 'Bash':
        cmd = HEREDOC.sub('<<HEREDOC\n', str(inp.get('command', '')))
        out = []
        for m in ABS.finditer(cmd):
            before = cmd[:m.start()]
            how = 'cd-only' if re.search(r"(?:^|[;&|(\s])cd\s+['\"]?$", before) else 'shell'
            out.append((os.path.normpath(m.group(1)), how))
        return out, []
    return [], []


def load(path):
    ents, bad = [], 0
    for line in open(path):
        if not line.strip(): continue
        try: ents.append(json.loads(line))
        except ValueError: bad += 1
    return ents, bad


def check(path, ok, deny=()):
    ents, bad = load(path)
    msgs = [e.get('message') or {} for e in ents]
    tools = [c for m in msgs for c in (m.get('content') or []) if isinstance(c, dict) and c.get('type') == 'tool_use']
    assistant = [m for m in msgs if m.get('role') == 'assistant']
    problems = []
    if not ents: problems.append('empty or unparseable transcript')
    elif not (tools or assistant): problems.append('no tool calls and no assistant turns')
    if ents and not any(m.get('stop_reason') == 'end_turn' for m in assistant): problems.append('no completed final assistant turn')
    if bad and not ents: problems.append(f'{bad} malformed lines only')
    flags, review = [], []
    for t in tools:
        acc, _ = accesses(t)
        for p, how in acc:
            if not p: continue
            p = os.path.normpath(p)
            if p in deny: flags.append((t.get('name'), how, p, 'denied to this arm')); continue
            if inside(p, ok): continue
            if how == 'cd-only': review.append((t.get('name'), p, str((t.get('input') or {}).get('command', ''))[:240]))
            else: flags.append((t.get('name'), how, p, ''))
    return problems, flags, review


def main(cfg):
    sessions = json.load(open(cfg)); status = 0; voided = set(); seen = {}
    for k in sessions:
        if k not in EXPECTED: print(f'{k}: UNRECOGNISED session key'); status = 1
    for key in EXPECTED:
        arm, sess = key.split('/')
        t = sessions.get(key)
        if arm in voided: print(f'{key}: VOID (an earlier session of this arm was void or unusable)'); status = 1; continue
        if not t or not os.path.exists(t): print(f'{key}: MISSING'); status = 1; voided.add(arm); continue
        real = os.path.realpath(t)
        if real in seen: print(f'{key}: UNUSABLE (same transcript as {seen[real]})'); status = 1; voided.add(arm); continue
        seen[real] = key
        problems, flags, review = check(t, allowed(arm, sess), DENY_BASE if arm == 'base' else ())
        if problems: print(f'{key}: UNUSABLE ({"; ".join(problems)})'); status = 1; voided.add(arm); continue
        if flags:
            print(f'{key}: VOID, {len(flags)} flag(s)'); status = 1; voided.add(arm)
            for name, how, p, note in flags[:12]: print(f'    {name} {how}: {p} {note}')
        else:
            print(f'{key}: ok' + (f', {len(review)} cd-only operation(s) to review' if review else ''))
        for name, p, cmd in review[:12]:
            print(f'    REVIEW {name} cd {p}  |  {cmd}')
            status = max(status, 2) if status != 1 else 1
    sys.exit(status)


if __name__ == '__main__':
    main(sys.argv[1])
