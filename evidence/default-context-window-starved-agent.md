---
name: A default 2048-token context starved a local coding agent
kind: finding
attached_to:
  - {to: separate-environment-faults, as: evidence+}
---
A local model server's default context of about 2048 tokens was nearly filled by the system prompt and task; setting it to 32768, with two other fixes, raised resolution from 0/10 to 3/10 and generation from 30% to 70%.

## Sources
- sources/repos/pepealonso95__TDAD.md: EXPERIMENTS.md; 10 astropy instances, single run; the context fix came with temperature 0 and a finish-signal fix, so effects are mixed

## History
- 2026-11-18 b148: created from the TDAD repo study
- 2026-11-19 b169: moved from check-the-scoring-instrument to separate-environment-faults (consolidation): member of the new idea separate-environment-faults
