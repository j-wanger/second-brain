---
name: Route to a strong model by estimated steps, not phrasing
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
A model classifier routes each request by operational complexity: an estimated 4+ steps or tool calls goes to the strong model, 1-3 to the fast one, and simple operations override ambitious phrasing.

## Sources
- sources/repos/google-gemini__gemini-cli.md: classifierStrategy.ts rubric; the classifier returns JSON with its reasoning first; unmeasured

## History
- 2026-11-17 b129: created from the Gemini CLI repo study
