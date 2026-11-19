# astra_fit.py: save one astra fit review (pi stdout) as review/themes/astra/<theme>-<round>.json and print its scores
#   python3 scripts/astra_fit.py <pi-output-file> <theme> <round>
import json, sys
t = open(sys.argv[1]).read(); d = json.loads(t[t.index('{'):t.rindex('}') + 1])
json.dump(d, open(f'review/themes/astra/{sys.argv[2]}-{sys.argv[3]}.json', 'w'), indent=1)
v1 = None
try: v1 = json.load(open(f'review/themes/astra/{sys.argv[2]}.json'))
except Exception: pass
print(sys.argv[2], d['verdict'], {k: (v1['scores'][k]['score'] if v1 else None, v['score']) for k, v in d['scores'].items()})
for c in d.get('top_changes', []): print('  -', c[:220])
