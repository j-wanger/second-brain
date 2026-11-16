---
name: Forcing strict schema output cut a bug finder's recall
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
---
Forcing strict schema output on one model cut a code-review finder's recall from 0.357 to 0.100 in a 15-PR A/B; free text with a tolerant parser was kept.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: model-strictness.ts; the finder and one model only

## History
- 2026-11-16 b39: created from the Kodus recall post
