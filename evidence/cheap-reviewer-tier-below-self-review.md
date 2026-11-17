---
name: A cheaper reviewer model scored at or below self-review
kind: finding
attached_to:
  - {to: small-model-for-narrow-helpers, as: evidence+}
---
As a cross-model reviewer of planted errors, a cheaper model tier (Gemini Flash) scored at or below same-model self-review.

## Sources
- notes/items/arxiv-org-abs-2610-01471.md: Section 5.7; review is a judging role, not a narrow helper job; the note infers cutting rounds rather than tier when spend must fall
- conflicts with: raw-reviewer-effort-flat-score

## History
- 2026-11-16 b65: created from the cross-model review paper
- 2026-11-17 f-b65: evidence- on small-model-for-narrow-helpers changed to evidence+ (verifier b65, log 10053): a reviewer is a judging role, not a narrow helper, so the finding supports sizing models per role rather than limiting narrow helpers; conflicts line kept
