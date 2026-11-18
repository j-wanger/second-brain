---
name: A tool reporter for agents prints one compact line per result
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Give a tool a reporter written for model context: one line per result, the shared directory prefix factored out, no code fragments, only paths and line ranges, and a one-line summary at the end.

## Sources
- sources/repos/kucherenko__jscpd.md: cpd-reporter ai.rs and BENCHMARK.md; its token count is compact-reporter-8x-fewer-tokens

## History
- 2026-11-18 b136: created from the jscpd repo study
