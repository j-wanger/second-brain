---
name: Record unmeasured cases with an attribution and count them all
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Separate the agent doing badly from no measurement: each unmeasured case records phase, kind and attribution (harness or agent); a timeout or mixed case counts as agent, and the coverage gate counts every unmeasured case.

## Sources
- notes/items/gh-fullsend-ai-agent-eval-harness.md: specs/016-unmeasured-cases, proposed, not shipped

## History
- 2026-11-16 b45: created from the agent-eval-harness study
