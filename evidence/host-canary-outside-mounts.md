---
name: A per-run canary outside every mount flags a leaked run
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Put a per-run random string in a file outside every mount, beside the hidden tests; if the string appears in the agent's output, the run is contaminated. Exact string match, no judge.

## Sources
- notes/items/arxiv-org-abs-2603-02277.md: proposed by the note, modelled on the paper's flag file; unmeasured

## History
- 2026-11-16 b17: created from SandboxEscapeBench
