---
name: Interrupting a wrapper left its sandbox running
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Ctrl-C to a wrapper script left the sandbox CLI and its VM running, since a non-interactive shell starts background commands with SIGINT ignored; the fix records the VM's pid and cancels by it.

## Sources
- sources/repos/smol-machines__smolvm.md: docs/throwaway-machine/references/traps.md; v1.20.2 on macOS arm64 and Ubuntu 24.04 aarch64 with a sleep 600 workload; behaviour differs by release and boot route

## History
- 2026-11-18 b157: created from the smolvm repo study
- 2026-11-18 f-b157: verifier b157 (log 20854): evidence+ moved from descendant-holds-the-handle to limits-outside-the-agent, beside kill-the-tree-while-the-child-lives, since the source shows a SIGINT that never reached a backgrounded process, not a held handle or stalled wait; the unrelated 'returned before teardown' sentence dropped
