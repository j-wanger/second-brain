---
name: Pre-fetched evidence dossiers raised cost without better grounding
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
---
Pre-fetched evidence dossiers from scout subagents left wrong citations at 2 against 2 over 24 artifacts but raised one host's runs from 7 to 12 subagents and ~4M to 10-11M tokens; a read-and-cite rule gave 0.94-0.99 at-line citations.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: 3 trials per cell, 48 runs, blind graders opening every cited location; without dossiers generators skipped reads and cited without line numbers; not shown for a large repo whose prompt names no files

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
