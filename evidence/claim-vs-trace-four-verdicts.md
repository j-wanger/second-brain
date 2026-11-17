---
name: Check each action claim against the agent's own trace, with four verdicts
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Check each claim an agent makes about an action against its own trace by fixed rules, giving corroborated, contradicted, uncorroborated, or insufficient evidence with a mandatory reason code such as result not logged or truncated.

## Sources
- notes/items/gh-azimuth-labs-git-agent-trace-integrity.md: verdicts.py; reference-free, rule-based
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: README; cannot-tell always carries a reason code such as tool_result_not_logged

## History
- 2026-11-16 b44: created from agent-trace-integrity; the trace, not the claim, decides; cannot-tell is its own verdict
- 2026-11-17 b89: Sources line from the repo note
