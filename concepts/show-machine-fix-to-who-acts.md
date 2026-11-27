---
name: Show a machine-made fix only to the one who will act on it
aliases: [author-only patch, fix shown on request]
kind: pattern
parent: null
theme: review-surface
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: review-only-the-anomalies, type: overlaps, why: "shared: reviewer attention is the binding cost; differs: that one lets a reliable check clear in-coverage changes and routes exceptions to people, this one routes a machine-made fix only to the party who will act on it"}
---
Show a machine-made fix only to the party who will act on it, such as the author; others see it on request. A reviewer shown the fix feels bound to vet it and slows review, though reviewers may want previews.

## Implementations
- notes/items/arxiv-org-abs-2507-13499.md: MetaMateCR hides a machine-made fix from the reviewer who asked for it, since reviewers felt bound to vet it

## History
- 2026-11-16 f-b50: created (verifier b50, log 7419): MetaMateCR routes machine output by role, a different mechanism from review-only-the-anomalies, where b50 had placed it; the line moved here and patch-shown-to-reviewers-slowed-review attached; placed under unchecked-verdicts beside review-only-the-anomalies, the closest hub
- 2026-11-17 b82: code-in-review-comment-addressed-more (evidence+) attached; statement unchanged
- 2026-11-24 b188: reviewers-asked-to-preview-ml-edits (evidence-) attached from Google's ML review edits; statement minimally reworded so the routing is not asserted as settled
- 2026-11-24 f-b188: reviewers-asked-to-preview-ml-edits narrowed to the uncomfortable reviewers the source names (verifier b188, log 23575); still evidence-; statement unchanged
- 2026-11-26 verification closeout: metadata aligned with the approved verification/8 (review/verification-8-metadata-2026-11-26.json): relation why (to review-only-the-anomalies)
