---
name: An agent's own reproducer pass was wrong a fifth to a half of the time
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Among tasks where a repair agent's own reproducer passed, hidden tests failed in 18 of 102 and 24 of 88 for one agent, and 128 of 248 and 77 of 145 for another.

## Sources
- notes/items/arxiv-org-abs-2506-08311.md: computed by the note from the study's result files; Claude 3.5 and GPT-4o, Python only; the second agent's flags come from an LLM judge reading trajectories; the first agent's reproducers also confirmed only 21% of tasks while 43% were really resolved

## History
- 2026-11-16 b16: created from the program-repair agent trajectory study
