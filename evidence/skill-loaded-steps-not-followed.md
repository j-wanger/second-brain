---
name: A skill was loaded every time but its steps were not run
kind: finding
attached_to:
  - {to: score-each-demand, as: evidence+}
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
Told to run a skill, one frontier model loaded its text every time but ran none of its steps in 0 of 46 sessions, at about twice the cost; a gate blocking source edits was bypassed through Bash 40 times.

## Sources
- sources/repos/garrytan__g-harness-evals.md: findings/2026-11-02; dev, three uncounted checks on near-saturated tasks; shows steps were not followed, not whether following them helps; the skill pack is the author's own

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
