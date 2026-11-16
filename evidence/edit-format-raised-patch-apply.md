---
name: A structured edit format raised patch application from 48.6% to 89.5%
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Unified diffs written by one model applied only 48.6% of the time; a function-level replace, insert and delete format that code applies raised that to 89.5%.

## Sources
- notes/items/arxiv-org-abs-2406-12952.md: SWT-Bench sections 4.2 and 5.2; GPT-4, 2024

## History
- 2026-11-16 b25: created from SWT-Bench
- 2026-11-16 f-b25: moved from answers-code-reads-go-through-typed-tools to deterministic-baseline-first (verifier b25, log 3173): it compares two text formats, not typed tool calls against parsed text; it shows structured edits that code applies; statement unchanged
