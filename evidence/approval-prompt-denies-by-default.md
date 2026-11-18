---
name: A capability-approval prompt denies on anything but a yes
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Ask the human to approve a capability expansion on the terminal device, not stdin the sandboxed child owns; deny automatically with no terminal, and treat a timeout (600 seconds), backend failure, malformed request or missing backend as a deny.

## Sources
- sources/repos/nolabs-ai__nono.md: crates/nono-cli/src/terminal_approval.rs, NOGENT.md (unmeasured)

## History
- 2026-11-18 b144: created from the nono repo
