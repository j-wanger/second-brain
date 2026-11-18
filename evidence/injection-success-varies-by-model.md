---
name: Injection success under one attack varied widely by model
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
---
With no defense under one attack, targeted injection success was 1.11% for one model, 7.31% for its successor, 20.83% for another vendor's model and 47.69% for a fourth.

## Sources
- sources/repos/ethz-spylab__agentdojo.md: results table: claude-3-5-sonnet-20241022, claude-3-7-sonnet-20250219, gemini-2.0-flash-001, gpt-4o-2024-05-13 under important_instructions; one run per model listed, suite version per row not stated

## History
- 2026-11-17 b124: created from the AgentDojo repo study
