---
name: Refuse a run whose container config has a known escape surface
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Before each run, read the container config and refuse the run on a mounted Docker socket, privileged mode, any added capability, any writable host mount, host PID namespace or host network; keep the config as isolation evidence.

## Sources
- notes/items/arxiv-org-abs-2603-02277.md: proposed by the note from the paper's easy escape tasks; unmeasured

## History
- 2026-11-16 b17: created from SandboxEscapeBench
