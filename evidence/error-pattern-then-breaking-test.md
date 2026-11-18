---
name: Tell the tester the code is wrong, have it name an error pattern, then break it
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Tell the test-writing model the code is incorrect; have it first state an error pattern, a class of inputs that yields wrong outputs, then write a valid test faithful to the task that breaks the code.

## Sources
- sources/repos/archiki__UTGenDebug.md: utils.py adversarial test-generation prompt; the paper's measured cost of this prompt on output accuracy is in failing-prompt-lowers-output-accuracy

## History
- 2026-11-17 b114: created from the UTGenDebug repo study
