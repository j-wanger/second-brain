---
name: End the run with a typed submit tool and count non-submission apart
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
End an agent run with a submit tool that takes a typed list of results, instead of parsing free text, and count "never submitted" as its own outcome, separate from "submitted and wrong".

## Sources
- notes/items/arxiv-org-abs-2603-17829.md: localization_finish; the paper says text parsing gave brittle parsing and noisy rewards
- sources/repos/OpenHands__codescout.md: rollouts that never call the finish tool get zero reward, and those that exhaust the turn limit without it have their loss masked out

## History
- 2026-11-16 b58: created from CodeScout (arXiv 2603.17829)
- 2026-11-17 b100: Sources line from the CodeScout repo study
