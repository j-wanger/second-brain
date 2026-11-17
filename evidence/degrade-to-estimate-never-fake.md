---
name: A missing measurement tool degrades to an estimate, never a faked count
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Layer evidence tools (greps, then syntax-tree scripts, then a model estimate); when a tool is missing, degrade the finding to an estimate or skip it, never fake a mechanical number, and record which tools each run had.

## Sources
- notes/items/gh-zhen-bo-smell-check.md: references/measurement.md (unmeasured)
- sources/repos/Zhen-Bo__smell-check.md: the repo study again; tools measure numbers, the agent judges meaning, and a clone percentage is skipped, not estimated, when jscpd is missing

## History
- 2026-11-16 b57: created from smell-check
- 2026-11-17 b109: Sources line from the smell-check repo study
