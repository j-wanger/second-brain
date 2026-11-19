---
name: Keep real credentials in a host proxy, fakes in the sandbox
aliases: [credential sentinel, scoped git proxy]
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Real credentials stay out of the sandbox: each secret there is a fake stand-in; a host proxy checks the operation (such as a push to one set branch) and swaps the real value in only on egress to allowed hosts.

## Sources
- notes/items/anthropic-com-engineering-claude-code-sandboxing.md: the cloud git proxy from the post and the credential-sentinel module in sandbox-runtime; read, not run
- notes/items/gh-antfu-dev-container.md: random placeholders minted per start; the broker refuses unknown, stale or misdirected placeholders and plain HTTP, and takes the host from the CONNECT target, never the client's Host header; stops token leaks, not data leaks
- notes/items/gh-nvidia-openshell.md: the relay swaps the real secret in only on outbound headers to approved endpoints and refuses a placeholder found in a request body
- notes/items/gh-trailofbits-coop.md: the guest holds a per-instance capability token; a host proxy checks it, injects the real key, and passes only listed model endpoints
- sources/repos/anthropics__sandbox-runtime.md: credential-sentinel.ts

## History
- 2026-11-16 b15: created from Anthropic's sandboxing post
- 2026-11-16 b20: Sources line from antfu/dev-container
- 2026-11-16 b22: Sources line from OpenShell
- 2026-11-16 b24: gained a Sources line from coop
- 2026-11-17 b114: Sources line from the sandbox-runtime repo study
- 2026-11-18 f-b157: limited by finding substitution-only-on-port-443 (only HTTPS on port 443 intercepted)
