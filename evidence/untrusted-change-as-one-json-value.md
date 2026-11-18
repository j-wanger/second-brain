---
name: "Untrusted change text enters the prompt as one JSON value"
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Change bytes and model-written titles enter a prompt only as one JSON-encoded value under a header marking it untrusted data. A reply that is not the asked-for JSON gets one repair call, then the step degrades under the agent's name.

## Sources
- sources/repos/saphan-ai__proven.md: Proven internal/agent/answer/answer.go; unmeasured

## History
- 2026-11-18 b154: created from the Proven repo study
