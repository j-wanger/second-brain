---
name: The triage judge only returns a verdict; workflow code acts on it
kind: technique
attached_to:
  - {to: judgment-only-narrows-the-guard, as: technique}
---
A model triage judge returns a verdict and calls no tools. Workflow code checks its fields and enums, caps the reason length, sends any verdict below high confidence to human review, and itself holds the permissions to close or implement.

## Sources
- sources/repos/ccusage__ccusage.md: contribution-gate verdict.nu and issue-judge.md; reason capped at 1200 characters (unmeasured)
- sources/repos/giampaolo__psutil.md: the changelog bot forces one submit tool with enum fields; code validates the decision and makes the edit, raising on any mismatch so nothing is written (unmeasured)

## History
- 2026-11-17 b118: created from the ccusage repo
- 2026-11-17 b127: Sources line from the psutil repo study; statement unchanged
