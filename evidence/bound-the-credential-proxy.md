---
name: Cap and jail the proxy that holds the credential
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Bound the credential-holding proxy itself: at most 256 connections and 256 concurrent requests, a 30-second upstream timeout, and an OS jail that fails closed when its filesystem-write and exec denial cannot be enforced.

## Sources
- sources/repos/trailofbits__coop.md: coop-proxy/src/proxy.rs and coop-proxy/src/jail.rs, Landlock on Linux, Seatbelt on macOS (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits coop repo study
