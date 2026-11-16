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

## History
- 2026-11-16 b15: created from Anthropic's sandboxing post
