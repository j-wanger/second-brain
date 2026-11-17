---
name: Tag outputs the harness forced and never pool them with spontaneous ones
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
When the turn budget ends without the required output, spend one extra turn demanding it, tag the result as forced, and report forced outputs apart from spontaneous ones.

## Sources
- sources/repos/TransformerOptimus__superscout.md: code/scout/episode.py, 40-turn budget then a "Stop exploring now" nudge

## History
- 2026-11-17 b107: created from the SuperScout repo study
