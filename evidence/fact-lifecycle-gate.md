---
name: Promote a learned fact on confirmations; retire it on contradictions
kind: technique
attached_to:
  - {to: note-is-a-bet, as: technique}
---
Activate a learned fact after 3 confirmations on sessions that edited different files; retire it when a decayed score, with contradictions weighted 5, drops below 0; inject it only while the waste it prevents still fires.

## Sources
- notes/items/arxiv-org-abs-2610-22732.md: lifecycle.py: K_PROMOTE=3, GAMMA=0.8, LAMBDA=5; injected only if the waste fired in at least 40% of at least 4 exercising sessions
- notes/items/gh-microsoft-tokeneconomizer.md: lifecycle.py, decay 0.8, contradictions weighted 5x; block capped at 4 facts and about 150 tokens

## History
- 2026-11-16 b30: created from TokenEconomizer
- 2026-11-16 b53: Sources line from the TokenEconomizer repo
