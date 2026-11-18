---
name: Re-encode screenshots under a byte cap, palette PNG before JPEG
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Re-encode each screenshot for the model under a 90000-byte cap, trying palette PNG at falling colour counts before JPEG at falling quality, since the vision model resamples to a fixed patch grid and extra bytes buy nothing.

## Sources
- sources/repos/google__gvisor.md: desktop_mcp.py SHOT_MAX_BYTES; applies to returned and saved images; unmeasured

## History
- 2026-11-17 b129: created from the gVisor repo study
