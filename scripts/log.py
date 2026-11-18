# log.py: append one decision to log.jsonl. Reads one JSON object from stdin, checks it, appends it.
# Usage (quote the heredoc delimiter so the shell does not touch backticks or $):
#   ./sb log <<'JSON'
#   {"batch": "b5", "source": "...", "concept": "...", "action": "refine", ...}
#   JSON
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__)); from store import *
x = json.loads(sys.stdin.read())
miss = [k for k in ('batch', 'action', 'why') if k not in x]
if miss: sys.exit(f'log: missing {miss}')
if x['action'] not in ACTIONS: sys.exit(f'log: action "{x["action"]}" not in {sorted(ACTIONS)}')
if x['action'] in ('new', 'refine', 'partial', 'attach', 'hold') and x.get('source'):
    t = note_text(x['source'])
    if t is None: sys.exit(f'log: source {x["source"]} not found')
    if not x.get('quote') or norm(x['quote']) not in norm(t): sys.exit('log: quote missing or not found verbatim in the source; nothing written')
with open(P('log.jsonl'), 'a') as f: f.write(json.dumps(x, ensure_ascii=False) + '\n')
print('logged', x['action'], x.get('concept'))
