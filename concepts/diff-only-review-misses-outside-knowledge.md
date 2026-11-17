---
name: A reviewer given only the diff misses what lies outside it
aliases: [diff-only review, out-of-diff context, patch-only reviewer]
kind: principle
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: checker-sees-intent-not-code, type: overlaps, why: "shared: give a reviewer intent and interface, not only code; differs: that one is a checker inheriting the code's bugs, this one a reviewer lacking context outside the change"}
---
A reviewer given only a change's diff misses defects whose needed knowledge lies outside it, such as usability or how the feature is meant to work. Give it the intent and interface, not just the diff.

## Implementations
- notes/items/arxiv-org-abs-2603-11078.md: reviewer recall dropped where the needed knowledge lived outside the diff (usability, functional suitability), which argues for giving reviewers intent and interface, not just the diff (no numbers in the note)

## History
- 2026-11-17 f-fix-b75: created (verifier fix-b75, log 12041): f-b74's store_gap said no idea states this, which makes the outcome new; CR-Bench line moved here from checker-sees-intent-not-code
- 2026-11-17 b83: ai-review-gave-no-knowledge-transfer (evidence+) attached from Zhong et al.; statement unchanged
