---
name: Write test rules that contradict the model's default
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
To tell following an instruction from default behaviour, write rules the model would not follow by default, such as one named tool or a fixed sort order, and record for each how the default diverges.

## Sources
- sources/repos/JinyiHan99__Skill-Use-Bench.md: exclusive fields in task files, e.g. pdftk only where the default is pypdf, alphabetical merge order where the default is the listed order

## History
- 2026-11-17 b96: created from the Skill-Use-Bench repo
