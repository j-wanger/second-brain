---
name: A continuous metric tripled signal-to-noise and improved decisions
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
  - {to: search-on-denser-proxy, as: evidence+}
---
Scoring with bits-per-byte instead of accuracy or pass@1 raised mean signal-to-noise from 10.0 to 31.5 and decision accuracy from 77% to 84%; MBPP went from 68% to 95%.

## Sources
- notes/items/arxiv-org-abs-2508-13144.md: Signal and Noise section 5.3; not measured for agents
- notes/items/gh-allenai-signal-and-noise.md: the README claims checkpoint averaging, a continuous metric and subtask filtering all raise the ratio and decision accuracy; paper not re-read

## History
- 2026-11-16 b16: created from Signal and Noise
- 2026-11-16 b20: Sources line from the signal-and-noise repo
