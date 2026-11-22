# session_signals.py: SessionStart hook (no-silent-failure, close-the-production-loop). If failure-signal capture has
# not run for 7 days, run it now; report anomalies, capture errors, and a capture that cannot run at all. Prints one
# JSON object for the hook: systemMessage for the owner, additionalContext for the session. Never blocks the session.
import json, os, subprocess, datetime, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SB = os.environ.get('SIGNALS_SB', 'sb')  # override only for testing the failure path
STATE = os.path.join(ROOT, 'review', 'signals', 'state.json')
msgs = []
try: st = json.load(open(STATE)); last = datetime.datetime.fromisoformat(st['last_run'])
except Exception as e: st, last = None, None; msgs.append(f'signals state unreadable ({e})')
age = (datetime.datetime.now() - last).days if last else None
if age is None or age >= 7:
    try:
        r = subprocess.run([os.path.join(ROOT, SB), 'signals', '--quiet'], cwd=ROOT, capture_output=True, text=True, timeout=240)
        out, code, err = [l for l in r.stdout.splitlines() if l.strip()], r.returncode, r.stderr.strip().splitlines()
    except Exception as e: out, code, err = [], 'none', [str(e)]
    if code or not out: msgs.append(f'signals capture FAILED (exit {code}): ' + ' | '.join((out + err)[-3:]))
    msgs += [l for l in out if l.startswith(('ANOMALY', 'SIGNALS ERROR'))]
    if out and not code: msgs.append(f"weekly capture ran (last run was {'never' if age is None else f'{age} days ago'}): " + (out[-1] if out else 'no output'))
elif st and st.get('errors'):
    msgs.append(f"last signals capture ({st['last_run']}) had {len(st['errors'])} errors; see review/signals/digest.md")
if msgs:
    text = 'Failure signals: ' + ' / '.join(msgs)
    print(json.dumps({'systemMessage': text, 'hookSpecificOutput': {'hookEventName': 'SessionStart', 'additionalContext': text}}))
