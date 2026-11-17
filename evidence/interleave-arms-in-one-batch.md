---
name: Interleave arms in one batch so drift hits them alike
aliases: [same-batch interleaving, rep-task-agent order]
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
  - {to: small-gaps-need-intervals, as: technique}
---
Order evaluation jobs by repetition, then task, then agent, so time-of-day or provider drift lands on every arm alike. In one study the same seed scored about 2.5 points higher in morning runs than evening runs.

## Sources
- notes/items/doi-org-10-5281-zenodo-23720889.md: exp/eval_interleaved.py; morning versus evening difference reported in §2

## History
- 2026-11-16 b7: created from the textbook-baselines preprint
- 2026-11-16 b39: Sources line added from the pi post
- 2026-11-16 f-b39: line from mariozechner-at-posts-2025-11-30-pi-coding-agent.md removed (verifier b39, log 5500): pi does not interleave arms; the proposal is the note author's for a project, already an applies line
