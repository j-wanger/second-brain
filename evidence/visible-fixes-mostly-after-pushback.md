---
name: Agents fixed visible failures mostly after a developer pushed back
status: dropped
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Of user-visible coding-agent failures with a visible fix, the agent fixed 91.49% after developer pushback, the developer took over in 5.52%, and the agent corrected itself unprompted in 2.99%.

## Sources
- sources/repos/ND-SaNDwichLAB__coding-agent-misalignment.md: repo poster, shares over the 1,504 episodes with a visible fix; model labels, only failures the developer pushed back on are counted

## History
- 2026-11-17 b99: created from the misalignment replication repo
- 2026-11-17 f-b99: dropped (verifier b99, log 14418): the inclusion rule admits only failures surfaced by developer pushback, so the low unprompted self-correction share is built into the sample; it cannot support self-correction-needs-external-signal, and no stored idea fits it
