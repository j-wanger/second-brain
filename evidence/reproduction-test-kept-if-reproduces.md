---
name: Keep a generated reproduction test only if it reproduces on the original code
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Generate reproduction tests from the issue as scripts that print reproduced, resolved or other; keep one only if it prints reproduced on the original code, normalize the survivors and pick the most common.

## Sources
- notes/items/arxiv-org-abs-2407-01489.md: section 3.3, generate_reproduction_tests.py
- notes/items/gh-openautocoder-agentless.md: repo study: 40 scripts sampled from the issue text alone; kept only if output contains Issue reproduced and neither other string (run_tests.py)
- sources/repos/OpenAutoCoder__Agentless.md: 40 samples (1 greedy, 39 sampled) run on the original repo, one picked by majority vote

## History
- 2026-11-16 b49: created from Agentless
- 2026-11-16 b57: Sources line from the Agentless repo study
- 2026-11-17 b100: Sources line from the Agentless repo study (sources/repos)
