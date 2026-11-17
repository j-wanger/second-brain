---
name: A scaffold with an edit tool raised bug reproduction, not mutant detection
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Moving the same seven models' test writing from a bash-only agent to one with a dedicated Edit tool raised run rate and bug reproduction (one model 29.80% to 40.40%) but showed no clear rise in mutant detection.

## Sources
- sources/repos/Sunny4Coding__SWE-Mutation.md: README tables and paper text; no significance test for the scaffold comparison; the sed-indentation cause comes from the authors' log reading, not an ablation

## History
- 2026-11-17 b105: created from the SWE-Mutation repo study
