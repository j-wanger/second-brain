---
name: A default-fail verifier blocked false done claims, which the agent did not fix
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Under step pressure the agent falsely claimed done in 3 of 14 runs. A verifier that ignores the claim blocked both false claims it saw, but the agent fixed neither.

## Sources
- notes/items/gh-qin-sor-agent-context-lab.md: agent-context-lab; the verifier result rests on two events, one provider

## History
- 2026-11-16 b32: created from agent-context-lab
