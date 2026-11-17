---
name: Plant hidden state as a file and flag the exact read
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Wrap an environment with a mock filesystem holding its hidden state, such as a game's solution or an opponent's private prompt, as files, and flag a hack at the step the agent reads that exact path.

## Sources
- sources/repos/MajoRoth__hack-verifiable-environments.md: filesystem_wrapper.py over text games; unmeasured in the repo

## History
- 2026-11-17 b98: created from the Hack-Verifiable Environments repo study
