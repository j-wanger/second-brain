# themes_pack.py: the theme map, and an input pack per theme for the theme writers (THEMES.md).
#   ./sb themes_pack            write review/themes/<theme>-pack.md for every theme in THEMES
import sys, os, glob, collections
sys.path.insert(0, os.path.dirname(__file__)); from store import *
THEMES = {  # owner decision 2026-11-18: themes are disciplines; each idea names its own (frontmatter "theme:"); scopes in review/themes/theme-definitions.md
    'context-engineering': 'Context engineering',
    'agent-memory': 'Agent memory',
    'harness-engineering': 'Harness engineering',
    'evaluation': 'Evaluation',
    'verification': 'Verification',
    'agent-boundaries': 'Agent boundaries',
    'improving-the-harness': 'Improving the harness',
    'review-surface': 'Review surface',  # owner decision 2026-11-24 (FRAMEWORK 8d): eighth theme
}
def theme_of(d): return d.fm.get('theme')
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
    for t, name in THEMES.items():
        out = [f'# Pack for theme "{name}" ({t})', '', 'Scope: see review/themes/theme-definitions.md. Ideas are grouped by their problem hub for context.', '']
        mine = [s for s, d in I.items() if theme_of(d) == t]
        for h in sorted({primary_hub(I[s]) for s in mine}):
            ids = sorted((s for s in mine if primary_hub(I[s]) == h), key=lambda s: (AG.get(s, {}).get('state') != 'agreed', s))
            out += [f'## Hub {h}', f'Problem: {H[h].statement}', '']
            for s in ids:
                d = I[s]; signed = AG.get(s, {}).get('state') == 'agreed'
                e = ev[s]; fp = [x for x in e if x[2] == 'evidence+']; fm = [x for x in e if x[2] == 'evidence-']; fx = [x for x in e if x[2] == 'mixed']; tq = [x for x in e if x[2] == 'technique']
                out += [f'### {s}' + (' (SIGNED)' if signed else ''), f'Statement: {d.statement}',
                        f'Kind: {d.fm.get("kind")}; parent: {d.fm.get("parent")}; also hubs: {[x.get("hub") for x in d.fm.get("hubs") or [] if x.get("role") == "also"]}',
                        'Relations: ' + '; '.join(f"{r.get('type')} {r.get('to')}" for r in d.fm.get('relations') or []),
                        f'Evidence: {len(fp)} findings for, {len(fm)} against, {len(fx)} mixed, {len(tq)} techniques; Implementations lines: {len(d.lines("Implementations"))}']
                out += [f'- against: [[{x[0]}]] {x[1].statement}' for x in fm[:4]]
                out += [f'- mixed: [[{x[0]}]] {x[1].statement}' for x in fx[:3]]
                out += [f'- for: [[{x[0]}]] {x[1].statement}' for x in fp[:3]]
                out += [f'- technique: [[{x[0]}]] {x[1].statement}' for x in tq[:3]]
                out += [f'- cited by {x}' for x in feats[s]] + ['']
        open(P('review', 'themes', f'{t}-pack.md'), 'w').write('\n'.join(out))
        print(t, len(' '.join(out).split()), 'words')
