---
name: A model monitor every two steps cost a tenth of wall-clock time
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A model monitor reading the agent's last 3 steps every 2 steps cost 10-12% of wall-clock time, while a deterministic stuck detector over recent events costs nothing per step.

## Sources
- notes/items/arxiv-org-abs-2604-13759.md: Cognitive Companion section 4.2; the deterministic contrast is OpenHands' StuckDetector, as the note reads it

## History
- 2026-11-17 b74: created from the Cognitive Companion paper
