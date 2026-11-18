---
name: "A checklist agent sees only the instruction; another executes it"
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Split testing in two: a checklist agent that sees only the build instruction, with no browser, writes test items; a separate detection agent executes them against the running app.

## Sources
- notes/items/arxiv-org-abs-2603-25226.md: section 3.4, checklist_generation.py, defect_detection.py
- sources/repos/friedrichor__WebTestBench.md: the checklist stage writes at most 20 categorized items in 5 turns; detection runs them in a browser under a 150-turn cap

## History
- 2026-11-16 b55: created, from the WebTestBench paper note
- 2026-11-17 b125: Sources line added from the WebTestBench repo study
