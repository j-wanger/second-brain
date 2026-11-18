# score_planted.py: score planted batch expectations (written before the batch ran) against what the batch logged.
#   ./sb score_planted review/runs/planted-b51
# An expectation is reached when the batch's log lines for that source reach the expected outcome: "attach"/"refine"
# reach the target idea (directly or through an evidence item attached to it); "new" means a new idea; "already" means
# no new idea and no change to the expected item.
import sys, os, re, json, glob
sys.path.insert(0, os.path.dirname(__file__)); from store import *
d = sys.argv[1]
exp = json.load(open(os.path.join(d, 'planted-b51-expectations.json'))); meta = json.load(open(os.path.join(d, 'planted-meta.json')))
batches = set(meta['batches'])
att = {}
for f in glob.glob(P('evidence', '*.md')):
    att[os.path.basename(f)[:-3]] = re.findall(r'\{to: ([\w-]+), as: ([\w+-]+)\}', open(f).read().split('\n---', 1)[0])
L = [json.loads(l) for l in open(P('log.jsonl')) if l.strip()]
rows = []
for n in exp['notes']:
    got = [l for l in L if l.get('source') == n['source'] and l.get('batch') in batches]
    reach = {}
    for l in got:
        c = l.get('concept')
        if l['action'] in ('refine', 'partial', 'new'): reach.setdefault(c, set()).add(l['action'])
        if l['action'] == 'attach':
            for to, a in att.get(c, []): reach.setdefault(to, set()).add(a)
            if c not in att and os.path.exists(P('concepts', f'{c}.md')): reach.setdefault(c, set()).add('attach')  # log names the idea, not the evidence item
    news = sum(1 for l in got if l['action'] == 'new')
    for e in n['expected']:
        if e['outcome'] == 'already': ok = news == 0 and not any(l.get('concept') == e['target'] and l['action'] != 'none' for l in got)
        elif e['outcome'] == 'new': ok = news > 0
        else: ok = e['target'] in reach
        pol = e.get('polarity'); pol_ok = None
        if ok and pol in ('evidence+', 'evidence-') and e['outcome'] == 'attach': pol_ok = pol in reach.get(e['target'], set())
        rows.append({'source': n['source'], 'outcome': e['outcome'], 'target': e['target'], 'confidence': e['confidence'], 'reached': ok, 'polarity_matches': pol_ok})
pair = meta['split_pair']
mi = [l for l in L if str(l.get('batch', '')).startswith('m-') and l['action'] == 'merge' and any(p in json.dumps(l) for p in ('per-step', 'hurt-weak'))]
res = {'expectations': len(rows), 'reached': sum(r['reached'] for r in rows),
       'by_confidence': {c: [sum(1 for r in rows if r['confidence'] == c and r['reached']), sum(1 for r in rows if r['confidence'] == c)] for c in ('high', 'medium', 'low')},
       'polarity_mismatches_among_reached': sum(1 for r in rows if r['polarity_matches'] is False),
       'split_pair_duplicates_merged_by_repair': len(mi),
       'rerun_new_ideas': sum(1 for l in L if l.get('source') == meta['rerun'] and l.get('batch') in batches and l['action'] == 'new'),
       'rows': rows}
json.dump(res, open(os.path.join(d, 'result.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != 'rows'}))
