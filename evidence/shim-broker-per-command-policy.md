---
name: Route commands through shims to a broker that holds the policy
kind: technique
attached_to:
  - {to: agent-inherits-ambient-capabilities, as: technique}
---
Put shim copies of command binaries on the agent's path that call a session broker; the broker authenticates the shim, its peer process and ancestry, and authorizes each command under that command's own policy and credentials.

## Sources
- sources/repos/nolabs-ai__nono.md: crates/nono-cli/src/tool-sandbox/shim.rs; README: git may call ssh under its own policy while the agent cannot (unmeasured)

## History
- 2026-11-18 b144: created from the nono repo
