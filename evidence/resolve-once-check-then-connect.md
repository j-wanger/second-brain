---
name: Check the host before DNS, then connect only to the checked addresses
kind: technique
attached_to:
  - {to: lethal-trifecta, as: technique}
---
At the egress proxy, check the hostname against the allowlist before resolving, resolve once, check the resulting addresses against a link-local and cloud-metadata deny floor no profile can override, and connect to those checked addresses, blocking DNS rebinding.

## Sources
- sources/repos/nolabs-ai__nono.md: crates/nono-proxy/src/filter.rs, NOGENT.md (unmeasured)

## History
- 2026-11-18 b144: created from the nono repo
