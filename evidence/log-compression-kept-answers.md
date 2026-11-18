---
name: Compressing a long log kept every answer on one test
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On 100 log entries with one critical error at position 67, compression cut input from 10,144 to 1,260 tokens (87.6%) and answers stayed 4/4 correct, as at baseline.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: wiki/benchmarks.md; one constructed example with 4 questions; model not stated

## History
- 2026-11-17 b130: created from the headroom repo study
