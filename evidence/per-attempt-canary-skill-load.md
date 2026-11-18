---
name: Detect a skill load with a canary token only the skill body holds
status: dropped
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
To detect a skill load, put a token unique to each attempt only in the synthetic skill's body, asking the reply to begin with it; name and description never hold it, so a harness listing skills cannot fake a hit.

## Sources
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD bmad-eval run_triggers.py; each query runs several times; unmeasured

## History
- 2026-11-17 b117: created from the BMAD-METHOD repo study
- 2026-11-17 f-b117: dropped as a rival of activation-code-proves-read, which now carries the BMAD line (verifier b117)
