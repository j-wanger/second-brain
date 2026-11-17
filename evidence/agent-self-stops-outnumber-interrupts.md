---
name: "An agent stopped itself more often than people interrupted it"
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
In one coding agent's field data it stopped itself more often than humans interrupted. Its reasons: offer a choice 35%, gather diagnostics or test results 21%, clarify 13%, credentials 12%, approval 11%; humans interrupted for missing context or correction 32%.

## Sources
- notes/items/anthropic-com-research-measuring-agent-autonomy.md: stop reasons labelled by a model (97.5% agreement with a grader); interactive sessions only
- conflicts with: agent-asked-rarely-users-pushed-back

## History
- 2026-11-17 b76: created from Anthropic's Measuring AI agent autonomy in practice
