---
name: Promote a failure to the regression set only once confirmed
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Add an observed failure to the regression set only once it is confirmed wrong and its expected result agreed, and keep representative passing cases too. Capability evals track what the agent cannot yet do; regression evals protect what it does.

## Sources
- notes/items/arize-com-resources-agent-evals-from-traces.md: Arize's tutorial, step 9; sensitive data is stripped before promotion

## History
- 2026-11-16 b15: created from Arize's agent-evals tutorial
