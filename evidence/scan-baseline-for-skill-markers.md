---
name: Fail an ablation run whose no-skill arm quotes the skill
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Generate fixtures inside the run's temp workspace, then scan every baseline response for the plugin's path, its script names and verbatim skill phrases, failing the run if the no-skill arm read the skill; it also fails with nothing to inspect.

## Sources
- sources/repos/trailofbits__skills.md: plugins/goal-prompt/evals/check_contamination.py and README.md; the checker has its own tests (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
