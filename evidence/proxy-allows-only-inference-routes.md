---
name: A credential proxy allows only the model calls the agent needs
status: dropped
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
The proxy injecting the model key denies every method, path and upstream but the inference calls the configured agent needs, with a local 403 before connecting, so a compromised guest cannot use the key for account or admin APIs.

## Sources
- sources/repos/trailofbits__coop.md: coop-proxy/src/proxy.rs operation_allowed_bytes and docs/credential-proxy.md; widening the list requires security review and tests (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits coop repo study
- 2026-11-18 f-b160: dropped (verifier b160, log 21306): credentials-held-by-proxy already cites this repository's proxy passing only listed model endpoints; that technique is at its body cap, so the method and path detail is not added there; a second study of one repository is not a second source
