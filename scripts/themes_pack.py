# themes_pack.py: the theme map, and an input pack per theme for the theme writers (THEMES.md).
#   ./sb themes_pack            write review/themes/<theme>-pack.md for every theme in THEMES
import sys, os, glob, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *
THEMES = {
    'agent-memory': ('Agent memory', ['store-fills-with-the-wrong-things', 'memory-recall-misses', 'derived-memory-drifts', 'stale-or-conflicting-facts', 'repeated-mistakes', 'context-budget']),
    'measuring-agents': ('Measuring agents', ['misleading-scores', 'unattributed-results', 'ground-truth-unknown']),
    'checking-agent-work': ('Checking agent work', ['unchecked-verdicts', 'liveness-misjudged']),
    'agent-boundaries': ('Agent boundaries', ['agent-oversteps-its-limits', 'untrusted-input-steers-the-agent', 'agent-changes-what-steers-it']),
    'how-agents-act': ('How agents act', ['wasted-model-calls', 'agent-misuses-its-tools', 'missing-information']),
    'scaling-and-improving': ('Scaling and improving the harness', ['work-split-across-agents', 'self-improvement-stalls']),
}
if __name__ == '__main__':
    I, V, H, AG = ideas(), evidence(), hubs(), agreed()
    ev = collections.defaultdict(list)
    for s, d in V.items():
        for a in d.fm.get('attached_to') or []: ev[a.get('to')].append((s, d, a.get('as')))
    feats = collections.defaultdict(list)
    for f in glob.glob(P('consumption', 'projects', '*', 'features', '*.md')):
        d = Doc(f); proj = f.split('/')[-3]
        for g in d.fm.get('governed_by') or []:
            if g.get('concept'): feats[g['concept']].append(f"{proj}/{d.slug}: {g.get('status')}: {g.get('how')}")
    os.makedirs(P('review', 'themes'), exist_ok=True)
    for t, (name, hs) in THEMES.items():
        out = [f'# Pack for theme "{name}" ({t})', '']
        for h in hs:
            ids = sorted((s for s, d in I.items() if primary_hub(d) == h), key=lambda s: (AG.get(s, {}).get('state') != 'agreed', s))
            out += [f'## Hub {h}', f'Problem: {H[h].statement}', '']
            for s in ids:
                d = I[s]; signed = AG.get(s, {}).get('state') == 'agreed'
                e = ev[s]; fp = [x for x in e if x[2] == 'evidence+']; fm = [x for x in e if x[2] == 'evidence-']; tq = [x for x in e if x[2] == 'technique']
                out += [f'### {s}' + (' (SIGNED)' if signed else ''), f'Statement: {d.statement}',
                        f'Kind: {d.fm.get("kind")}; parent: {d.fm.get("parent")}; also hubs: {[x.get("hub") for x in d.fm.get("hubs") or [] if x.get("role") == "also"]}',
                        'Relations: ' + '; '.join(f"{r.get('type')} {r.get('to')}" for r in d.fm.get('relations') or []),
                        f'Evidence: {len(fp)} findings for, {len(fm)} against, {len(tq)} techniques; Implementations lines: {len(d.lines("Implementations"))}']
                out += [f'- against: [[{x[0]}]] {x[1].statement}' for x in fm[:4]]
                out += [f'- for: [[{x[0]}]] {x[1].statement}' for x in fp[:3]]
                out += [f'- technique: [[{x[0]}]] {x[1].statement}' for x in tq[:3]]
                out += [f'- cited by {x}' for x in feats[s]] + ['']
        open(P('review', 'themes', f'{t}-pack.md'), 'w').write('\n'.join(out))
        print(t, len(' '.join(out).split()), 'words')
