---
name: Runtime evidence found exploits a transcript reader missed
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
  - {to: deterministic-baseline-first, as: evidence+}
---
A runtime checker over sandbox events reached 96% accuracy on 144 runnable cells against 36% for a transcript-only LLM detector; static analysis recovered 77-100% of adjudicated exploit chains against 23-94% for an LLM scanner.

## Sources
- notes/items/arxiv-org-abs-2609-11028.md: sec 6; the structural verdict needs no model call and takes under two minutes

## History
- 2026-11-16 b18: created from BenchShield
