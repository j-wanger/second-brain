---
name: Derive the judge delimiter nonce from the inputs so requests stay cacheable
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Fence untrusted judge inputs with nonce-tagged delimiters whose nonce is a hash of the prompt name and full rendered inputs, not random: still unforgeable by the inputs, while identical requests stay cacheable.

## Sources
- sources/repos/lloydjf__ratchet.md: ratchet/judge/delimiters.py; cited evidence steps absent from both traces are dropped (unmeasured)

## History
- 2026-11-18 b138: created from the Ratchet repo study; nonce-on-judge-markers asks for a random code, which would make every judge request unique
