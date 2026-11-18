---
name: Swap in a secret only when the destination is verified three ways
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
A host TLS proxy scans decrypted guest traffic for placeholders and substitutes a secret only when the SNI matches its allowed hosts, the IP was resolved for that host and TLS was intercepted; the Host header must match the SNI.

## Sources
- sources/repos/superradcompany__microsandbox.md: crates/network/lib/engine/secrets/handler.rs and docs/security/secrets.mdx; other detected placeholders trigger a block by default (unmeasured)

## History
- 2026-11-18 b158: created from the microsandbox repo study; credentials-held-by-proxy states the general swap and is at its body cap
