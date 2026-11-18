---
name: Headline tokens over all attempts per completed task
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Headline cost as tokens over all attempted tasks divided by tasks completed, shown n/a, never 0, when none completes; keep errored tasks' spent tokens and always show the pass rate beside it.

## Sources
- sources/repos/basicmachines-co__basic-memory.md: agent_tasks driver.py and loop.py; judge tokens kept out of the headline (unmeasured)

## History
- 2026-11-17 b116: created from the Basic Memory repo note
