import json, os, sys, subprocess
S = os.environ.get("OVERSTATE_DIR") or os.path.dirname(os.path.abspath(__file__))
os.environ['SB_ROOT'] = S + '/plant'
sys.path.insert(0, '/Users/jwang/second-brain/scripts')
import overstate as o
o.ROOT = S + '/plant'
key = json.load(open(S + '/key/key.json'))
head = subprocess.run(['git', '-C', o.ROOT, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
lines = list(o.added_lines('5742fce7^', head))
planted = {(k['file'], k['planted'].split(': ', 1)[1].strip()) for k in key}
res = {'plants': [], 'false_flags': [], 'n_lines': len(lines)}
seen = set()
for f, src, text in lines:
    hits = o.check(src, text)
    pk = (f, text.strip())
    if pk in planted:
        seen.add(pk)
        k = next(k for k in key if (k['file'], k['planted'].split(': ', 1)[1].strip()) == pk)
        res['plants'].append({'file': f, 'form': k['form'], 'caught': bool(hits), 'hits': hits, 'planted': text})
    elif hits:
        res['false_flags'].append({'file': f, 'hits': hits, 'text': text})
res['unmatched_plants'] = sorted(map(list, planted - seen))
c = sum(p['caught'] for p in res['plants'])
res['caught'] = c
print(f"caught {c}/{len(key)}; false flags {len(res['false_flags'])}/{len(lines) - len(res['plants'])}; unmatched {len(res['unmatched_plants'])}")
for p in res['plants']:
    print(('HIT ' if p['caught'] else 'MISS'), p['form'], p['hits'], '|', p['planted'][:150])
for x in res['false_flags']:
    print('FF', x['hits'], x['text'][:150])
json.dump(res, open(S + '/result.json', 'w'), indent=1)
