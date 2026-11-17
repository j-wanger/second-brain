---
name: Train a trajectory verifier on hidden-test labels
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Train a model verifier to answer YES or NO on an agent's run, each example labelled by whether hidden tests resolved the task, and build training sets with negatives at 0.5, 1, 2 and 4 times the positives.

## Sources
- sources/repos/SWE-Gym__SWE-Gym.md: create_rm_data.ipynb; the input is the whole trajectory
- sources/repos/SWE-Gym__SWE-Gym.md: parse_to_orm_data.py; for a second scaffold the input is the issue, the code spans the agent identified and the patch hunks with 5 lines of context

## History
- 2026-11-17 b104: created from the SWE-Gym repo study
- 2026-11-17 b104: second Sources line, the second scaffold's verifier input
