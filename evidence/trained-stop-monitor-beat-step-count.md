---
name: A trained stop monitor saved more tokens than a step-count rule
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
At a 5% false-positive budget, a small trained failure monitor saved 20.4% of tokens against 12.5% for a per-step baseline and 11.4% for a control using step count only.

## Sources
- notes/items/arxiv-org-abs-2608-03222.md: Fail-Fast, Restart-Smart, Qwen3.6-27B; the monitor's training labels need the hidden tests; the step-count control got about half the savings with no model

## History
- 2026-11-16 b51: created from Fail-Fast, Restart-Smart
