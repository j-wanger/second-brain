---
name: An agent tool turns any error into the safe full-run answer
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
A test-selection tool never crashes: any exception or timeout returns a result telling the agent to run the full suite, with the call timeout set below the clients' own tool-call timeouts.

## Sources
- sources/repos/PramodBasavarajMenasi__siftwise.md: src/siftwise/mcp/server.py; a 30 s API timeout under Codex's 60 s default; the token is redacted from every result

## History
- 2026-11-17 b102: created from the siftwise repo study
