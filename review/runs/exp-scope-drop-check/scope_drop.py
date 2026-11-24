# scope_drop.py: flag a finding whose name and statement drop a qualifier that its source note item carries
# (model family, hedge, measure). Preregistered as sources/runs/exp-scope-drop-check.md.
#   python scripts/scope_drop.py <batch> <commit>      prints one line per finding created in <batch>: FLAG/ok, log line, reasons
import sys, os, re, json, subprocess
ROOT = os.environ.get('SB_ROOT') or os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
MODEL = re.compile(r'\b(sonnet|haiku|opus|gpt[-\w.]*|gemini|qwen\w*|llama\w*|claude|codex|deepseek\w*|mistral|kimi|glm)\b', re.I)
UNIV = re.compile(r'\b(every|all|any|only|never|always|none)\b', re.I)
HEDGE = re.compile(r"\b(can|could|may|might|up to|not significant|suggest\w*|preliminary)\b", re.I)
MEASURE = re.compile(r'\b(retrieval|recall|precision|latency|tokens?|cost)\b', re.I)
def git_show(commit, path):
    r = subprocess.run(['git', 'show', f'{commit}:{path}'], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None
def note_item(src, n):
    t = open(os.path.join(ROOT, src)).read()
    m = re.search(rf'^### {n}\..*?(?=^### |\Z)', t, re.M | re.S)
    return m.group(0) if m else ''
def finding(text):
    name = re.search(r'^name:\s*(.*)$', text, re.M).group(1)
    body = text.split('---', 2)[2].strip().split('\n## ')[0].strip()
    return name, body
def check(name, stmt, item):
    head = item.split('\n', 1)[0]; quote = ' '.join(l[1:] for l in item.split('\n') if l.startswith('>'))
    ns = (name + ' ' + stmt).lower(); why = []
    models = {m.lower() for m in MODEL.findall(head + ' ' + quote)}
    if models and not MODEL.search(ns): why.append('model ' + '/'.join(sorted(models)) + ' dropped')
    hedges = {h.lower() for h in HEDGE.findall(head + ' ' + quote)}
    if hedges and not HEDGE.search(stmt): why.append('hedge ' + '/'.join(sorted(hedges)) + ' dropped')
    meas = {m.lower().rstrip('s') for m in MEASURE.findall(head)}
    miss = [m for m in meas if m not in ns]
    if miss: why.append('measure ' + '/'.join(sorted(miss)) + ' dropped')
    return why
if __name__ == '__main__':
    B, commit = sys.argv[1], sys.argv[2]
    for i, l in enumerate(open(os.path.join(ROOT, 'log.jsonl')), 1):
        if f'"batch": "{B}"' not in l: continue
        d = json.loads(l)
        if d.get('action') not in ('attach', 'new') or not d.get('concept'): continue
        txt = git_show(commit, f"evidence/{d['concept']}.md")
        if not txt or 'kind: finding' not in txt or f'{B}: created' not in txt: continue
        m = re.search(r'note item (\d+)', d.get('why', ''))
        if not m: continue
        name, stmt = finding(txt); why = check(name, stmt, note_item(d['source'], m.group(1)))
        print(('FLAG' if why else 'ok  '), i, d['concept'], '; '.join(why))
