---
name: Tie each network connection to the binary that made it
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
At the egress proxy, resolve each connection's calling process, canonicalize its path, hash the live executable and collect its ancestry, so the policy can say which binaries may reach which hosts.

## Sources
- notes/items/gh-nvidia-openshell.md: OpenShell's binary-identity crate, via procfs; unmeasured
- sources/repos/NVIDIA__OpenShell.md: hashes the leaf and ancestor /proc/<pid>/exe objects; command-line paths never authorize, and an unhashable executable denies the connection; unmeasured

## History
- 2026-11-16 b22: created from OpenShell
- 2026-11-17 b100: Sources line from the OpenShell repo study
