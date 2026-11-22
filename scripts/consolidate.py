# consolidate.py: apply consolidation decisions to the store, by code (agents only propose).
#   ./sb consolidate merge  <from> <into> "<why>"           two ideas are one: <from> folds into <into>
#   ./sb consolidate demote <idea> <parent> technique|finding+|finding- "<why>"
#                                                           not an idea: it becomes an evidence item on <parent>
#   ./sb consolidate drop   <idea> "<why>"                  out of scope; refused if evidence depends on it alone
# Signed-off ideas are refused unless --owner is given (the owner decided in the Atlas).
# Every reference to the old idea (evidence attached_to, parent, relations) moves to the surviving idea.
import sys, os, re, json, glob
sys.path.insert(0, os.path.dirname(__file__)); from store import *

args = [a for a in sys.argv[1:] if a != '--owner']; OWNER = '--owner' in sys.argv
DAY = os.environ.get('SB_DAY', '2026-11-18'); BATCH = os.environ.get('SB_BATCH', 'c')  # a later pass names its own batch
def die(m): sys.exit(f'consolidate: {m}')
def cpath(s): return P('concepts', s + '.md')
def epath(s): return P('evidence', s + '.md')
def read(p): return open(p).read()
def split(t):
    _, fm, body = t.split('---', 2); return fm, body
def join(fm, body): return '---' + fm + '---' + body
def add_history(body, line): return body.rstrip('\n') + f'\n- {DAY} {BATCH}: {line}\n'
def set_key(fm, key, val):
    if re.search(rf'^{key}:.*$', fm, re.M): return re.sub(rf'^{key}:.*$', f'{key}: {val}', fm, count=1, flags=re.M)
    return fm.rstrip('\n') + f'\n{key}: {val}\n'
def section(body, name):
    m = re.search(rf'^## {name}\n(.*?)(?=^## |\Z)', body, re.M | re.S)
    return [l for l in (m.group(1).split('\n') if m else []) if l.startswith('- ')]
def add_lines(body, name, lines):
    have = set(section(body, name)); new = [l for l in lines if l not in have]
    if not new: return body
    m = re.search(rf'^## {name}\n(.*?)(?=^## |\Z)', body, re.M | re.S)
    if m:
        block = m.group(1).rstrip('\n') + '\n' + '\n'.join(new) + '\n\n'
        return body[:m.start(1)] + block + body[m.end(1):]
    i = body.find('\n## History'); i = len(body) if i < 0 else i
    return body[:i] + f'\n## {name}\n' + '\n'.join(new) + '\n' + body[i:]
def log(concept, action, why):
    with open(P('log.jsonl'), 'a') as f:
        f.write(json.dumps({'batch': BATCH, 'source': None, 'concept': concept, 'action': action, 'why': why, 'store_gap': None}, ensure_ascii=False) + '\n')
def signed(s): return agreed().get(s, {}).get('state') == 'agreed'
def need_live(s):
    if not os.path.exists(cpath(s)) or not Doc(cpath(s)).live: die(f'{s} is not a live idea')
def guard(s):
    if signed(s) and not OWNER: die(f'{s} is signed off; only the owner decides (pass --owner after an Atlas decision)')

def retarget(old, new, skip=()):
    """Point every reference to `old` at `new`; drop references that would point a file at itself; dedupe."""
    for p in glob.glob(P('consumption', 'projects', '*', 'features', '*.md')):  # features cite ideas in governed_by
        t = read(p); fm, body = split(t)
        if not re.search(rf'concept: {re.escape(old)},', fm): continue
        if new is None or re.search(rf'concept: {re.escape(new)},', fm): fm = re.sub(rf'^\s*- \{{concept: {re.escape(old)},.*\n', '', fm, flags=re.M)
        else:  # the status was judged against the old idea: mark it for a re-check
            fm = re.sub(rf'^(\s*- \{{concept: ){re.escape(old)}(, status: )\w+', rf'\g<1>{new}\g<2>partial', fm, flags=re.M)
            fm = re.sub(rf'(concept: {re.escape(new)}, status: partial, how: ")', rf'\g<1>[moved from {old} by consolidation; re-check] ', fm)
            if f'- {old}:' in body: body = body.replace(f'- {old}:', f'- {new}: [moved from {old}; re-check]')
            elif not re.search(rf'^- {re.escape(new)}:', body, re.M):
                gl = f'- {new}: [moved from {old} by consolidation; re-check]'
                body = re.sub(r'(^## Gaps\n)', rf'\g<1>{gl}\n', body, count=1, flags=re.M) if '## Gaps' in body else body.replace('\n## History', f'\n## Gaps\n{gl}\n\n## History', 1)
        open(p, 'w').write(join(fm, body))
    for p in glob.glob(P('concepts', '*.md')) + glob.glob(P('evidence', '*.md')):
        s = os.path.basename(p)[:-3]
        if p in skip or (p == cpath(old)): continue
        t = read(p); fm, body = split(t); fm0 = fm
        if new is None:
            fm = re.sub(rf'^\s*- \{{to: {re.escape(old)},.*\n', '', fm, flags=re.M)
        else:
            fm = re.sub(rf'\{{to: {re.escape(old)},', f'{{to: {new},', fm)
            if p == cpath(new): fm = re.sub(rf'^\s*- \{{to: {re.escape(new)},.*\n', '', fm, flags=re.M)  # no self-relation
        par = re.search(r'^parent:\s*(\S+)', fm, re.M)
        if par and par.group(1) == old:
            np = new if new and p != cpath(new) else (Doc(cpath(old)).fm.get('parent') or 'null')
            fm = re.sub(r'^parent:.*$', f'parent: {np}', fm, count=1, flags=re.M)
        # dedupe identical frontmatter list lines (same target and role)
        seen, out = set(), []
        for l in fm.split('\n'):
            k = re.sub(r', why: .*', '', l.strip()) if l.strip().startswith('- {to:') else None
            if k and k in seen: continue
            if k: seen.add(k)
            out.append(l)
        fm = '\n'.join(out)
        if fm != fm0: open(p, 'w').write(join(fm, body))

cmd = args[0] if args else ''
if cmd == 'merge':
    frm, into, why = args[1], args[2], args[3]
    need_live(frm); need_live(into); guard(frm)
    if frm == into: die('same idea')
    a, b = Doc(cpath(frm)), Doc(cpath(into))
    fm, body = split(read(cpath(into)))
    body = add_lines(body, 'Implementations', section(split(read(cpath(frm)))[1], 'Implementations'))
    al = list(dict.fromkeys((b.fm.get('aliases') or []) + (a.fm.get('aliases') or []) + [a.fm.get('name', frm)]))
    fm = set_key(fm, 'aliases', '[' + ', '.join(json.dumps(x) if (',' in x or ':' in x) else x for x in al) + ']')
    open(cpath(into), 'w').write(join(fm, add_history(body, f'merged in {frm} ({why})')))
    fm, body = split(read(cpath(frm)))
    open(cpath(frm), 'w').write(join(set_key(fm, 'merged_into', into), add_history(body, f'merged into {into}: {why}')))
    retarget(frm, into)
    import subprocess
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'fitcap.py'), cpath(into)], capture_output=True)
    if Doc(cpath(into)).body_words > 250:  # merged lines are kept verbatim; set on main by code, never by an agent
        ifm, ibody = split(read(cpath(into)))
        open(cpath(into), 'w').write(join(set_key(ifm, 'cap_exempt', json.dumps(f'{DAY} set on main: {frm} merged in, its lines kept verbatim')), ibody))
    log(into, 'merge', f'consolidation: {frm} merged into {into}: {why}')
    print('merged', frm, '->', into)
elif cmd == 'demote':
    s, parent, as_, why = args[1], args[2], args[3], args[4]
    need_live(s); need_live(parent); guard(s)
    if as_ not in ('technique', 'finding+', 'finding-'): die('as must be technique, finding+ or finding-')
    kind, att = ('technique', 'technique') if as_ == 'technique' else ('finding', 'evidence+' if as_ == 'finding+' else 'evidence-')
    d = Doc(cpath(s))
    ev = s if not os.path.exists(epath(s)) else s + '-as-' + kind
    if os.path.exists(epath(ev)): die(f'evidence {ev} already exists')
    src = section(split(read(cpath(s)))[1], 'Implementations')
    if not src: die(f'{s} has no Implementations lines to carry as Sources')
    stmt = re.sub(r'^Applied to [^:]{1,80}:\s*', '', d.statement)
    stmt = stmt[0].upper() + stmt[1:]
    name = json.dumps(d.fm.get('name', s), ensure_ascii=False)
    open(epath(ev), 'w').write(f'---\nname: {name}\nkind: {kind}\nattached_to:\n  - {{to: {parent}, as: {att}}}\n---\n{stmt}\n\n## Sources\n' + '\n'.join(src) +
                               f'\n\n## History\n- {DAY} {BATCH}: demoted from idea {s}: {why}\n')
    import subprocess
    subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'fitcap.py'), epath(ev)], capture_output=True)
    if Doc(epath(ev)).body_words > 150:  # the idea's lines are kept verbatim; set on main by code, never by an agent
        efm, ebody = split(read(epath(ev)))
        open(epath(ev), 'w').write(join(set_key(efm, 'cap_exempt', json.dumps(f'{DAY} set on main: demoted idea {s}, its lines kept verbatim')), ebody))
    fm, body = split(read(cpath(s)))
    fm = set_key(set_key(fm, 'status', 'dropped'), 'demoted_to', ev)
    open(cpath(s), 'w').write(join(fm, add_history(body, f'demoted to {kind} {ev} on {parent}: {why}')))
    retarget(s, parent, skip=(epath(ev),))
    fm, body = split(read(cpath(parent)))
    open(cpath(parent), 'w').write(join(fm, add_history(body, f'{s} demoted to {kind} {ev}, attached here ({why})')))
    log(parent, 'move', f'consolidation: idea {s} demoted to {kind} {ev} on {parent}: {why}')
    print('demoted', s, '->', ev, 'on', parent)
elif cmd == 'drop':
    s, why = args[1], args[2]
    need_live(s); guard(s)
    dep = [e for e, d in evidence().items() if [a.get('to') for a in d.fm.get('attached_to') or []] == [s]]
    if dep: die(f'{s} is the only idea for evidence {dep}; demote or merge instead')
    fm, body = split(read(cpath(s)))
    open(cpath(s), 'w').write(join(set_key(fm, 'status', 'dropped'), add_history(body, f'dropped: {why}')))
    retarget(s, None)
    log(s, 'none', f'consolidation: dropped as out of scope: {why}')
    print('dropped', s)
else:
    die('usage: merge <from> <into> "<why>" | demote <idea> <parent> technique|finding+|finding- "<why>" | drop <idea> "<why>"')
