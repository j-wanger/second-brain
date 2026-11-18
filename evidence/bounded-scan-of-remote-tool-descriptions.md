---
name: Bound and compact untrusted remote tool descriptions
kind: technique
attached_to:
  - {to: tool-descriptions-are-untrusted-input, as: technique}
---
Treat remote catalog tool descriptions as untrusted: scan at most 4 x 180 characters of each before normalizing, compact it to 180, and never copy catalog names or descriptions into the system prompt.

## Sources
- sources/repos/openclaw__openclaw.md: src/agents/tool-search.ts and docs/tools/tool-search.md (unmeasured)

## History
- 2026-11-18 b147: created from the OpenClaw repo study
