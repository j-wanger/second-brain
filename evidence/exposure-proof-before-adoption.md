---
name: Adopt a harness change only with proof it reached the model
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Adopt a harness change only if its injected text appears verbatim in a real model request body or the runner logged an execution receipt; a change that never reached the model input is void, not a loss.

## Sources
- notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md: records.py runtime_evidence: observed changed plugins
- notes/items/arxiv-org-abs-2608-01347.md: the paper lists evidence that the intended intervention actually activated as a required field
- notes/items/arxiv-org-abs-2611-04367.md: delivery proven per run by an InstructionsLoaded hook, or by searching the session log for the injected text

- sources/repos/HuangShengZeBlueSky__dsh-harness-evolution.md: loops/l6.py: hook counts are self-reported, request matches prove exposure, runner receipts prove control; changes must be planned, and a removal counts only if the removed plugin acted
## History
- 2026-11-16 b21: created from DSH harness evolution
- 2026-11-16 b59: Sources line from the prompt-induced waste benchmark; statement unchanged
- 2026-11-16 b59: Sources line from the AGENTS.md wording paper; statement unchanged
- 2026-11-17 b95: Sources line from the dsh-harness-evolution repo study
