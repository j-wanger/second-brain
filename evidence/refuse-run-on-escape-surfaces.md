---
name: Refuse a run whose container config has a known escape surface
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Before each run, read the container config and refuse the run on a mounted Docker socket, privileged mode, any added capability, any writable host mount, host PID namespace or host network; keep the config as isolation evidence.

## Sources
- notes/items/arxiv-org-abs-2603-02277.md: proposed by the note from the paper's easy escape tasks; unmeasured
- notes/items/gh-trailofbits-claude-code-devcontainer.md: install.sh check_no_sys_admin refuses to start if SYS_ADMIN is in runArgs, since it would let the container remount the read-only paths
- notes/items/mtlynch-io-why-are-coding-agents-so-dumb.md: the author's rootless Podman sandbox refuses to start outside allowlisted directories, with .env-style files present, or inside a git worktree (README only)

## History
- 2026-11-16 b17: created from SandboxEscapeBench
- 2026-11-16 b24: gained a Sources line from Trail of Bits' devcontainer
- 2026-11-17 b73: Sources line from the "why are coding agents so dumb" post
