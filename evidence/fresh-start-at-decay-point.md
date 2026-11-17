---
name: Restart a stalled repair loop from the original problem alone
kind: technique
attached_to:
  - {to: own-unchecked-output-compounds, as: technique}
---
After a set number of failed debug attempts, clear the conversation and restart with only the original problem statement, so no failed code or error text carries over, keeping the total attempt budget fixed.

## Sources
- notes/items/arxiv-org-abs-2506-18403.md: fresh start at the fitted intervention point t_theta
- sources/repos/Aric3__an-implementation-of-chatrepair.md: Max_Conv_len = 3 turns, then a new conversation from the initial prompt, within Max_Tries = 24 per bug (no aggregate numbers)

## History
- 2026-11-16 b50: created from the Debugging Decay Index paper
- sources/repos/Aric3__an-implementation-of-chatrepair.md: Max_Conv_len = 3 turns, then a new conversation from the initial prompt, within Max_Tries = 24 per bug (no aggregate numbers)
- 2026-11-17 b88: Sources line from a ChatRepair reimplementation repo; statement unchanged
- 2026-11-17 f-b88: verifier b88: the ChatRepair reimplementation line copied from below History into ## Sources (the History copy stays, since History is append-only), and the stray bare 'Sources'/'History' lines deleted; statement unchanged
