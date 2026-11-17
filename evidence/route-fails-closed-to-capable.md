---
name: A routing judge's bad verdict sends the request to the capable model
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
A model judge forecasts whether a cheap model will solve the request; a deterministic threshold, raised by capability-boundary category, picks the tier, and any malformed, empty or unavailable verdict routes to the capable model.

## Sources
- sources/repos/BerriAI__litellm.md: complexity_router README and capability_classifier.py; the judge sees no tool results or assistant turns

## History
- 2026-11-17 b89: created from the litellm repo note; the miss that costs quality is avoided
