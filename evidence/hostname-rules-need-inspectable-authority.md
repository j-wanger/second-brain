---
name: Hostname allow rules fail closed unless the proxy can see the authority
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
In a strict mode on by default, a hostname-based allow rule applies only where the proxy can inspect the request authority (plain HTTP or intercepted TLS); non-intercepted HTTPS that only a hostname rule would allow is denied.

## Sources
- sources/repos/superradcompany__microsandbox.md: crates/network/lib/model/config/types.rs and engine/tls/proxy.rs (unmeasured)

## History
- 2026-11-18 b158: created from the microsandbox repo study
