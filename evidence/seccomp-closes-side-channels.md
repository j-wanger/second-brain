---
name: Block the syscalls that slip past file and network limits
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
  - {to: lethal-trifecta, as: technique}
---
After setting no-new-privileges, install a seccomp filter that blocks network syscalls, VM sockets (under WSL2 a path to launching Windows processes), ptrace, process_vm calls and all io_uring calls.

## Sources
- notes/items/gh-openai-codex.md: codex-linux-sandbox seccomp.rs; unmeasured; the WSL2 risk is inferred for the note's own setup

## History
- 2026-11-16 b22: created from the Codex sandbox crates
- 2026-11-19 b168: attached to lethal-trifecta as technique (promotion pass): blocking network and VM-socket syscalls closes outbound channels that file and network limits miss
