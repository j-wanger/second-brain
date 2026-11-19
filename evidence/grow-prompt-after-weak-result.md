---
name: Grow the prompt one part at a time after each weak result
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
Start with a minimal prompt (the signature); after each weak result, push refined prompts that each add one part (usage snippets, doc comment, body, or the failing test plus its error), skip identical prompts, and record which refiner made each.

## Sources
- notes/items/arxiv-org-abs-2302-06527.md: generateTests.ts worklist and refiners; snippet matching by name is ambiguous
- notes/items/gh-githubnext-testpilot.md: repo study: each prompt records parent prompt, test id and refiner name; the worklist dedups by assembled prompt text and the error retry fires once
- notes/items/arxiv-org-abs-2302-06527.md: RQ5 ablation: removing any refiner hurt, though 7.3% of refined prompts lost a pass the smaller prompt had
- sources/repos/githubnext__testpilot.md: the repo study: all prompt parts start off; refiners add snippets, doc comment, body, or the failing test with its error as a comment, and a retry prompt is never retried

## History
- 2026-11-16 b54: created from TestPilot
- 2026-11-16 f-b54: Sources line qualifying the technique with the 7.3% regression, moved from the dropped bigger-prompt-lost-passes (verifier b54, log 8165)
- 2026-11-16 b57: Sources line from the TestPilot repo study
- 2026-11-17 b128: Sources line from the TestPilot repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): grows a one-shot prompt part by part
