"""Per-request token accounting for exp-navigation agents (Codex r2: transcripts repeat a response's usage across entries).
One record per message.id, taking the maximum of each counter. Usage: python3 accounting.py <transcript dir>... > accounting.json
Counters are the runtime's reported fields (input_tokens = new uncached input; cache_read / cache_creation separate).
No dollar cost: billing rules for this runtime are not available to this session."""
import glob, json, os, sys
F = ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens', 'output_tokens')
rows = []
for d in sys.argv[1:]:
    for meta in sorted(glob.glob(os.path.join(d, 'agent-*.meta.json'))):
        label = json.load(open(meta)).get('description', ''); per = {}
        for line in open(meta.replace('.meta.json', '.jsonl')):
            try: m = (json.loads(line).get('message') or {})
            except ValueError: continue
            u, mid = m.get('usage'), m.get('id')
            if not u or not mid: continue
            cur = per.setdefault(mid, {k: 0 for k in F})
            for k in F: cur[k] = max(cur[k], u.get(k) or 0)
        tot = {k: sum(r[k] for r in per.values()) for k in F}
        rows.append({'workflow': os.path.basename(d.rstrip('/')), 'agent': label, 'requests': len(per), **tot})
json.dump(rows, sys.stdout, indent=1)
