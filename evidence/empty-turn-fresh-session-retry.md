---
name: Retry an empty turn in a fresh session; re-prompt a violation by name
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
When an agent turn returns success with no text, retry it once in a new session, since accumulated context is the likeliest cause; answer a malformed reply or gate violation with at most two re-prompts naming the exact breach.

## Sources
- sources/repos/kunchenguid__backpass.md: README (unmeasured)

## History
- 2026-11-18 b136: created from the backpass repo study
