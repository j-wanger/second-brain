---
name: An egress proxy filters domains and injects credential headers
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
A forward proxy for sandboxed subprocesses allows or denies by domain and injects per-domain credential headers, terminating TLS only for domains with header rules. It does not see the model's own API calls, tool-server traffic or file tools.

## Sources
- sources/repos/cyrusagents__cyrus.md: EgressProxy.ts (unmeasured)

## History
- 2026-11-17 b121: created from the Cyrus repo study
