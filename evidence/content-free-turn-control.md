---
name: Control a review message with a content-free extra turn
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To test a message given at a stop point, add an arm whose message only says "submit again to confirm", so the effect of one more turn is separated from the effect of the message's content.

## Sources
- notes/items/gh-swe-agent-swe-agent-tree-main-tools-review-on-submit-m.md: proposed by the note for SWE-agent's submit review; not run
- notes/items/gh-affaan-m-ecc.md: a placebo arm with the same number of denials but generic questions, plus a minus-target arm without the target question

## History
- 2026-11-16 b15: created from the SWE-agent review_on_submit_m study
- 2026-11-16 b20: Sources line from ECC's GateGuard evaluation
