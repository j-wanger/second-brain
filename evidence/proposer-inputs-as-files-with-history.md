---
name: Give a coding-agent proposer its inputs as files plus a rebuilt history
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Give an agent proposer the parent and its feedback as files, not in the prompt, plus a history rebuilt each iteration from every prior plan and score; a missing output falls back to the parent, so acceptance rejects it.

## Sources
- sources/repos/gepa-ai__gepa.md: src/gepa/oa/proposers/claude_code_agent.py; write isolation between concurrent proposers is by instruction only; unmeasured

## History
- 2026-11-17 b127: created from the GEPA repo study
