---
name: Trimming advertised tool definitions cut their per-turn cost
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A tool server's per-turn definition cost fell from 9,797 to 2,832 tokens, the last step by dropping the advertised output schema while still returning structured content.

## Sources
- sources/repos/reticlehq__reticle.md: bench/CONFIDENCE.md; one run per server, not re-run; a later measurement gives 5,378 tokens per turn for an 18-tool default, so dated figures disagree

## History
- 2026-11-18 b152: created from the Reticle repo study
