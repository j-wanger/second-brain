---
name: Cancel in-progress CI only off main, and time-limit every job
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Let CI cancel superseded in-progress runs only for pull requests, never for main, and give every job a timeout.

## Sources
- notes/items/gh-omnara-ai-omnara.md: .github/workflows/ci.yaml

## History
- 2026-11-16 b37: created from Omnara
- 2026-11-16 f-b37: moved from limits-outside-the-agent to retry-only-on-the-cause, beside superseded-tip-guard (verifier b37, log 5129): a CI concurrency rule governs CI runs, not a self-scheduling agent's budget
