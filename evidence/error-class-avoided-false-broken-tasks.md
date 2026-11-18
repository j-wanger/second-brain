---
name: A separate host-error class kept five sound tasks from being reported broken
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
In a 60-instance SWE-bench Verified audit, classing host failures as ERROR rather than scoring them 0 kept five instances that were never broken from being reported as broken. One author-run batch.

## Sources
- sources/repos/bugyal__skeptic.md: results/swe-bench-verified/2026-09-25-batch60/README.md; the tool author's own run

## History
- 2026-11-17 b117: created from the skeptic repo study
