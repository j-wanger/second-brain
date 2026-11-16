---
name: Adopt a harness change only with proof it reached the model
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Adopt a harness change only if its injected text appears verbatim in a real model request body or the runner logged an execution receipt; a change that never reached the model input is void, not a loss.

## Sources
- notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md: records.py runtime_evidence: observed changed plugins

## History
- 2026-11-16 b21: created from DSH harness evolution
