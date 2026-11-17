---
name: Run arms in shuffled order from identical fresh state
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Within each block, run every arm in shuffled order from an identical fresh workdir and a fresh fake $HOME, check a hard spend cap before each arm, and keep each run's transcript and diff.

## Sources
- notes/items/arxiv-org-abs-2607-12161.md: runner.py run_block; median gap between runs 10.8 s, inside the cache window, so cache carryover remains
- notes/items/arxiv-org-abs-2608-01347.md: the sibling repo's runner.py: fresh workdir and fake HOME per arm, seeded random order per block, dollar cap before each block, provider-billed cost
- sources/repos/PointFiveLabs__ai-efficiency-benchmark.md: runner.py gives each run a fresh workdir and fake HOME, scrubs CLAUDE, ANTHROPIC and RTK variables, loads project settings only, seeds arm order per block and checks a spend cap before each run

## History
- 2026-11-16 b18: created from Token Reduction Is Not Cost Reduction
- 2026-11-16 b59: Sources line from the prompt-induced waste benchmark; statement unchanged
- 2026-11-16 f-b59: arXiv 2608.01347 Sources line no longer credits runner.py with prompt SHA-256 hashes (verifier b59, log 9063): those are in the paper's own Appendix C run ledger, not the sibling repo's runner
- 2026-11-17 b102: Sources line from the PointFive benchmark repo
