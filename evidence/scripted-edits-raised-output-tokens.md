---
name: Writing edits as scripts raised output tokens with edit size
kind: finding
attached_to:
  - {to: agent-writes-programs-over-tools, as: evidence-}
---
When edits had to be written as Python through a code tool, one agent's output tokens rose +39.9% on SWE-bench, and the extra tokens tracked edit size (Spearman rho +0.49, n=100).

## Sources
- sources/repos/hyang0129__onlycodes.md: q1_edit_friction_investigation.md; the authors cannot separate edit verbosity from debug-loop verbosity; earlier versions gave +0.23 and +0.36

## History
- 2026-11-17 b131: created from the onlycodes repo study
