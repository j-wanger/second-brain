---
name: Give a coding-agent proposer its inputs as files plus a rebuilt history
kind: technique
attached_to:
  - {to: mutation-reads-the-population, as: technique}
---
Give an agent proposer the parent and its feedback as files, plus a history rebuilt each iteration from prior plans and scores; a missing output falls back to the parent, recorded as a no-op since noise can rescore it.

## Sources
- sources/repos/gepa-ai__gepa.md: src/gepa/oa/proposers/claude_code_agent.py; write isolation between concurrent proposers is by instruction only; unmeasured

## History
- 2026-11-17 b127: created from the GEPA repo study
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
