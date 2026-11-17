---
name: A root AGENTS.md cut an agent's time and output tokens but not total tokens
kind: finding
attached_to:
  - {to: precompute-before-the-question, as: evidence+}
---
On small real PR tasks, a root AGENTS.md cut median Codex wall-clock time 28.6% (98.6 s to 70.3 s) and median output tokens 16.6%; median input and total tokens did not move. Correctness was not measured.

## Sources
- notes/items/arxiv-org-abs-2601-20404.md: Table 1; 10 repos, one run per task per condition; the no-file arm could still read the file through git
- notes/items/arxiv-org-abs-2601-20404.md: the note's recount of the released data: 113 usable pairs, faster with the file in 79 and slower in 34 (sign test p < 0.001)

## History
- 2026-11-16 b67: created from the AGENTS.md efficiency paper
