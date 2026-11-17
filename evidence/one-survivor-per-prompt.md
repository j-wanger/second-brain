---
name: Prompt with one surviving mutant and ask for a test that detects it
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Add one surviving mutant's source to the prompt, say the previous tests cannot detect this change, and ask for a test that does; append the new tests and loop until every mutant dies or no unused survivor remains.

## Sources
- notes/items/arxiv-org-abs-2308-16557.md: MuTAP augmented_prompt.py, Algorithm 5; it shows code to the test writer
- sources/repos/ExpertiseModel__MuTAP.md: the repo's augmented_prompt.py builds the prompt from each surviving mutant with the cannot-detect wording; re-prompting only for rows with mutation score below 1

## History
- 2026-11-16 b54: created from MuTAP
- 2026-11-17 b93: Sources line added from the MuTAP repo study
