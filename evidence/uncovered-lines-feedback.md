---
name: Show the agent the lines it added that no test ran
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
After the agent's first test run, give it a deterministic list of its added lines that no test executed, so the gap it acts on is named line by line.

## Sources
- notes/items/arxiv-org-abs-2607-18057.md: the paper's recommended coverage feedback loop; untested by the authors
- notes/items/doi-org-10-1145-3180155-3180164.md: DeFlaker's report gives a failing test the changed lines it ran and prints changed lines no test ran as "Diff has gone untested"

## History
- 2026-11-16 b13: created from the agentic PR coverage study
- 2026-11-16 b64: Sources line from the DeFlaker study note
