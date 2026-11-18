---
name: Draft first, then ask questions given the spec and the draft
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
Round 1 writes code; round 2 asks questions given the spec and that code, or returns none; round 3 rewrites the code with the answers.

## Sources
- notes/items/arxiv-org-abs-2406-00215.md: Okanagan, OK_PROMPT_CLARIFY_Q_V1
- sources/repos/jie-jw-wu__human-eval-comm.md: repo study: a second call returns questions or a NO_QUESTIONS sentinel; questions, when present, replace the code as the reply; the clarify prompt it quotes takes only the problem, not the round-1 code, so it does not support asking given that code

## History
- 2026-11-16 b41: created from the HumanEvalComm paper
- 2026-11-17 b133: Sources line from the HumanEvalComm repo study; statement unchanged
- 2026-11-18 f-b133: human-eval-comm Sources line now says its clarify prompt passes only the problem, so it does not support the statement's asking-given-the-code part (verifier b133, log 18396)
