---
name: An agent's own reproducer pass was wrong a fifth to a half of the time
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Among tasks where a repair agent's own reproducer passed, hidden tests failed in 18 of 102 and 24 of 88 for one agent, and 128 of 248 and 77 of 145 for another.

## Sources
- notes/items/arxiv-org-abs-2506-08311.md: computed by the note from the study's result files; Claude 3.5 and GPT-4o, Python only; the second agent's flags come from an LLM judge reading trajectories; the first agent's reproducers also confirmed only 21% of tasks while 43% were really resolved
- sources/repos/ARiSE-Lab__understanding-apr-agents.md: T6 table, the same 128 of 248 and 77 of 145; the repo's reproducer README gives 58.5% and 55.2% for these runs against T6's 26.3% and 17.2%, a different denominator

## History
- 2026-11-16 b16: created from the program-repair agent trajectory study
- 2026-11-17 b86: Sources line from the study's supplementary repo
