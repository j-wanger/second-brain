---
name: Jail a headless proposer and let unlisted tools auto-deny
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Run a headless coding-agent proposer in an OS jail with only its work directory writable and web tools denied; in non-interactive print mode a permission allowlist becomes a strict whitelist, since unlisted tools auto-deny.

## Sources
- sources/repos/gepa-ai__gepa.md: src/gepa/oa/sandbox.py, bubblewrap on Linux and Seatbelt on macOS; the network is shared for the eval server; unmeasured

## History
- 2026-11-17 b127: created from the GEPA repo study
