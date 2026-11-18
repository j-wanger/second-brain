---
name: A simulated user holding the unflawed spec grades and answers questions
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
To score clarifying questions over turns, give a model playing the user both the original and the flawed task description; it rates each question's quality and writes answers that go back to the agent for a second attempt.

## Sources
- sources/repos/jie-jw-wu__human-eval-comm.md: PROMPT_EVALUATE_QUESTIONS and the second-round message; question-judge-disagreed-with-humans records the paper's limit on this judge (unmeasured here)

## History
- 2026-11-17 b133: created from the HumanEvalComm repo study
