---
name: Forcing strict schema output cut a bug finder's recall
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
---
Forcing strict schema output on one model cut a code-review finder's recall from 0.357 to 0.100 in a 15-PR A/B; free text with a tolerant parser was kept.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: model-strictness.ts; the finder and one model only
- sources/repos/kodustech__kodus-ai.md: model-strictness.ts code comment, true positives 15 to 4; strict left off for Claude, text fallback handles format

## History
- 2026-11-16 b39: created from the Kodus recall post
- 2026-11-16 b48: Sources line added from Tenki's per-bug reviewer benchmark
- 2026-11-16 f-b48: Sources line from tenki-cloud-blog removed (verifier b48, log 7185): the figure is the note author's earlier run citing the Kodus post already listed
- 2026-11-18 b136: Sources line added from the kodus-ai repo study
