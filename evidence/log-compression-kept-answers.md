---
name: Compressing a long log kept every answer on one test
kind: finding
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: evidence+}
---
On 100 log entries with one critical error at position 67, compression cut input from 10,144 to 1,260 tokens (87.6%) and answers stayed 4/4 correct, as at baseline.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: wiki/benchmarks.md; one constructed example with 4 questions; model not stated

## History
- 2026-11-17 b130: created from the headroom repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
