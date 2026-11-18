---
name: Extract a skill only past five stop questions
kind: technique
attached_to:
  - {to: lesson-reach-needs-independent-cases, as: technique}
---
A skill extractor over past sessions defaults to writing nothing and stops unless the procedure is unknown to a competent agent, not already covered, concrete, likely to recur, and broader than one incident; it reads at least two sessions.

## Sources
- sources/repos/google-gemini__gemini-cli.md: agents/skill-extraction-agent.ts; the two-session rule is waived for a clearly stable recurring workflow; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
