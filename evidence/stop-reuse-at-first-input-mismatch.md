---
name: On resume, stop reusing cached results at the first input mismatch
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Key each cached step result by its position plus a hash of its inputs, and on resume stop reusing at the first mismatch, so a changed upstream result never feeds a cached downstream one.

## Sources
- notes/items/gh-tintinweb-pi-subagents.md: pi-subagents' workflow journal; read, not run
- notes/items/gh-algorithmicsuperintelligence-openevolve.md: run-level form; checkpoints keyed by an evaluation id and a config digest with API keys removed, so a resume refuses runs whose config changed

## History
- 2026-11-16 b15: created from tintinweb/pi-subagents
- 2026-11-16 b20: Sources line from OpenEvolve
- 2026-11-17 b68: Sources line from LangGraph
- 2026-11-17 f-b68: LangGraph Sources line moved to its own technique, resume-reruns-only-unfinished-steps (verifier b68, log 10584): it keys by checkpoint id and task path, not inputs, and has no stop-at-mismatch rule; statement unchanged
- 2026-11-18 b160: Sources line from the pi-subagents repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21262): sources/repos/tintinweb__pi-subagents.md line removed: notes/items/gh-tintinweb-pi-subagents.md already cites the same journal; a second study of one repository is not a second source; statement unchanged
