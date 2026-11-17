---
name: A selection gain reported only on mixed-outcome items
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: evidence+}
---
A critic's Best@8 was 73.8 against 57.9 random, but only on the 148 of 500 instances whose outcomes were already known to be mixed; across all 500 the gain is about 4.7 points.

## Sources
- notes/items/arxiv-org-abs-2603-03800.md: section 4.2; the 4.7-point overall figure is the note's inference, since the other instances cannot change
- notes/items/openhands-dev-blog-20260506-the-verification-stack.md: a vendor post relays the abstract's Best@8 +15.9 over Random@8 with no mention that it holds only on the mixed-outcome subset

## History
- 2026-11-16 b13: created from the rubric-supervised critic paper
- 2026-11-16 b48: Sources line added from OpenHands' verification-stack post
