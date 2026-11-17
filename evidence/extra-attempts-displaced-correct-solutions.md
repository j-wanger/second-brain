---
name: An extra attempt displaced correct solutions with plausible wrong ones
kind: finding
attached_to:
  - {to: coverage-then-selection, as: evidence+}
---
On 570 problems one model alone resolved 17.0%; with a second model's fallback attempt the pair resolved 18.9%, but the first model's share fell to 15.3%, as plausible incorrect solutions displaced non-plausible correct ones.

## Sources
- sources/repos/Aider-AI__aider.md: 2024-06-02 main SWE Bench post; at most two attempts, pass@1 unhinted; the authors say extra attempts usually increase or at least maintain resolved counts

## History
- 2026-11-17 b87: created from the aider repo note
