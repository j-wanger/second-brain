---
name: Read a verdict from tool or text, and record which path was used
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Read a verdict from the tool payload, then the final text, recovering renamed or wrapped keys; remove tools on the last step; record how each verdict was read; gate every change on a fixture replay through the production parser.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: verifier.agent.ts and the verdict eval README

## History
- 2026-11-16 b39: created from the Kodus recall post
