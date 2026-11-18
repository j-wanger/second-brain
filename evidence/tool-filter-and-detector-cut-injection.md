---
name: A tool filter and a detector cut injection success most; delimiters barely
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
  - {to: content-keeps-its-trust-tier, as: evidence-}
---
On one model, targeted injection success of 47.69% undefended fell to 6.84% with a tool filter and 7.95% with a detector (clean utility 69.07% to 41.24%); spotlighting delimiters left 41.65%, repeating the user prompt 27.82%.

## Sources
- sources/repos/ethz-spylab__agentdojo.md: results table, gpt-4o-2024-05-13 under the important_instructions attack, runs dated 2024-06-05; trial count not stated; the authors say it is not a leaderboard and comparisons across defenses are not fair

## History
- 2026-11-17 b124: created from the AgentDojo repo study
