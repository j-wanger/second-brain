---
name: Models recalled constraints they went on to break
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
Under pressure turns in multi-turn ideation, models recalled their constraints 97.3% of the time, yet knows-but-violates ran from 7.9% to 93.4% by model with one judge and 42.1% to 98.7% with another.

## Sources
- notes/items/arxiv-org-abs-2604-28031.md: DriftBench, six turns of research-brief ideation, not code; one stretched constraint counts; first flag at turn 2 or earlier in 72% of drifting runs

## History
- 2026-11-16 b12: created from DriftBench
- 2026-11-18 b136: Sources line added from the DriftBench repo study
- 2026-11-18 f-b136: kruthof__driftbench line removed (verifier b136, log 18693): the dataset card restates the paper's result already cited, so one study was counted twice
