---
name: Refuse a run whose container config has a known escape surface
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
  - {to: isolation-layer-matches-threat, as: technique}
---
Before each run, read the container config and refuse the run on a mounted Docker socket, privileged mode, any added capability, any writable host mount, host PID namespace or host network; keep the config as isolation evidence.

## Sources
- notes/items/arxiv-org-abs-2603-02277.md: proposed by the note from the paper's easy escape tasks; unmeasured
- notes/items/gh-trailofbits-claude-code-devcontainer.md: install.sh check_no_sys_admin refuses to start if SYS_ADMIN is in runArgs, since it would let the container remount the read-only paths

## History
- 2026-11-16 b17: created from SandboxEscapeBench
- 2026-11-16 b24: gained a Sources line from Trail of Bits' devcontainer
- 2026-11-17 b73: Sources line from the "why are coding agents so dumb" post
- 2026-11-17 f-b73: verifier b73 (log 11237): Lynch sandbox line removed; it checks workspace contents, not container config; now its own technique refuse-start-on-workspace-leaks
- 2026-11-19 f-b168: verifier b168 (log 22473): attached to isolation-layer-matches-threat as technique: it closes the escape surfaces the statement's container clause requires; kept on fixed-boundary-over-approvals
