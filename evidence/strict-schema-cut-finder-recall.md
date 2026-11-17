---
name: Forcing strict schema output cut a bug finder's recall
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
---
Forcing strict schema output on one model cut a code-review finder's recall from 0.357 to 0.100 in a 15-PR A/B; free text with a tolerant parser was kept.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: model-strictness.ts; the finder and one model only
- notes/items/tenki-cloud-blog-benchmarking-ai-code-reviewers.md: cited from an earlier internal run, as a reason not to force a finding format on reviewers for scoring

## History
- 2026-11-16 b39: created from the Kodus recall post
- 2026-11-16 b48: Sources line added from Tenki's per-bug reviewer benchmark
