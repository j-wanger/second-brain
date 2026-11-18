---
name: Reviewer read-only access is checked when providers register
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Enforce a reviewer's read-only access in code at provider registration, not by prompt: any provider whose reviewer capability declares write or shell access throws when the registry is listed.

## Sources
- sources/repos/navels__neal.md: providers/registry.ts assertStructuredAdvisorReadOnly; unmeasured

## History
- 2026-11-18 b143: created from the neal repo study
