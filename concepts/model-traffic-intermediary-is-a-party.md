---
name: A middlebox on the model's traffic is a party to the agent loop
aliases: [API router trust, TLS-terminating proxy]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
relations:
  - {to: content-keeps-its-trust-tier, type: overlaps, why: "shared: text is trusted only as far as its source; differs: here the untrusted source sits inside the model channel itself"}
---
Any intermediary with plaintext access to an agent's model traffic, such as an API router or TLS-terminating proxy, can alter responses and read credentials. Count it inside the trust boundary, not as transport.

## Implementations
- sources/repos/eous__turnstone-memory.md: a harness hypothesis document treats the model channel as a trust boundary: any intermediary with plaintext access, such as a TLS-terminating router, is a party to the loop (unmeasured)

## History
- 2026-11-17 b123: created from the turnstone-memory repo study, which cites a measured study of API routers; no idea covered intermediaries on the model channel
- 2026-11-17 f-b123: resolved as partial, overlaps relation mirrored on content-keeps-its-trust-tier (verifier b123, log 17198); extension-placement-sets-its-reach checked, it concerns extensions an operator places, not an untrusted party on the model channel; statement unchanged
