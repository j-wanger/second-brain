---
name: Tie each network connection to the binary that made it
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
At the egress proxy, resolve each connection's calling process, canonicalize its path, hash the live executable and collect its ancestry, so the policy can say which binaries may reach which hosts.

## Sources
- notes/items/gh-nvidia-openshell.md: OpenShell's binary-identity crate, via procfs; unmeasured

## History
- 2026-11-16 b22: created from OpenShell
