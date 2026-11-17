---
name: Prose could not make a model check control data byte for byte
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Told in prose to reject malformed control data, one model accepted an unclosed JSON carrier in 6 of 6 trials; told to use a real parser it ran one yet rejected 0/3, parsing its own repaired retyping.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: two other models rejected it 1/1 each; duplicate, type-invalid and unsafe-id variants were rejected 9/9; the proposed script-owned guard is untested

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
