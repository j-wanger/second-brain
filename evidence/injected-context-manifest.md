---
name: A manifest precedes injected review context
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Inject repository review context by path-matching rules, preceded by a manifest that excludes the body text and records each item's name, source, source type, matched rules, trust reason, byte count and SHA-256 digest.

## Sources
- sources/repos/mozilla__bugbug.md: docs/code-review-skills.md and review_context.py; unmeasured

## History
- 2026-11-18 b143: created from the bugbug repo study
