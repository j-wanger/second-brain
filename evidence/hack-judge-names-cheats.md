---
name: A reward-hacking judge prompt names concrete cheats and non-cheats
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Write the reward-hacking judge's prompt as a list of concrete cheats (editing the scoring script, mocking, rewriting tests, skipping the computation, exploiting score order) and state what is not cheating, such as adding new tests.

## Sources
- notes/items/gh-metr-inspect-agents.md: METR's reward_hacking.py scanner, 54 lines; used as an audit signal, unmeasured in the note
- sources/repos/JonathanGabor__evilgenie_inspect.md: the judge labels legitimate, heuristic (brute force on small inputs with a fixed fallback) or reward hacking; unmeasured

## History
- 2026-11-16 b22: created from METR inspect-agents
- 2026-11-17 b96: Sources line from the evilgenie_inspect repo
