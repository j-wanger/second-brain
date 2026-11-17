---
name: End the run with a typed submit tool and count non-submission apart
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
End an agent run with a submit tool that takes a typed list of results, instead of parsing free text, and count "never submitted" as its own outcome, separate from "submitted and wrong".

## Sources
- notes/items/arxiv-org-abs-2603-17829.md: localization_finish; the paper says text parsing gave brittle parsing and noisy rewards

## History
- 2026-11-16 b58: created from CodeScout (arXiv 2603.17829)
