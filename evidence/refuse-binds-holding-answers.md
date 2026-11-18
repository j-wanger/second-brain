---
name: Refuse to start when a sandbox bind would expose what the agent must not see
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Before launching, check every path bound into the agent's sandbox and refuse to start if one contains the ground truth, the output directory, the harness clone or the user's home.

## Sources
- sources/repos/code-philia__Req2Test-Bench.md: req2test/inference/run_agent.py

## History
- 2026-11-17 b119: created from the Req2Test-Bench repo
