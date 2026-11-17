---
name: Propose environment facts from trace shapes with no model call
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Propose environment facts from traces with no model call, from fixed evidence shapes: a failing command form followed by a working one, refused hosts, empty version-control probes, test-label repairs, and missing environment values.

## Sources
- notes/items/arxiv-org-abs-2610-22732.md: envfacts.py; an LLM proposer is added after it, with host-checked detectors
- notes/items/gh-microsoft-tokeneconomizer.md: observe.py and envfacts.py, five families; optional LLM proposer every 3 sessions

## History
- 2026-11-16 b30: created from TokenEconomizer
- 2026-11-16 b53: Sources line from the TokenEconomizer repo
