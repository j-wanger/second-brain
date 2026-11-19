---
name: Re-encode screenshots under a byte cap, palette PNG before JPEG
status: dropped
kind: technique
attached_to: []
---
Re-encode each screenshot for the model under a 90000-byte cap, trying palette PNG at falling colour counts before JPEG at falling quality, since the vision model resamples to a fixed patch grid and extra bytes buy nothing.

## Sources
- sources/repos/google__gvisor.md: desktop_mcp.py SHOT_MAX_BYTES; applies to returned and saved images; unmeasured

## History
- 2026-11-17 b129: created from the gVisor repo study
- 2026-11-18 f-fix-b131: detached from keep-loaded-context-small and dropped (verifier b129 log 17922, re-raised by verifier fix-b131): the cap saves bandwidth and disk, not context, since the model resamples to a fixed grid; no held idea covers not paying for detail the consumer discards
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
- 2026-11-19 f-b169: verifier b169 (log 22563): stale attachment removed; the item stays dropped as f-fix-b131 ruled (the cap saves bandwidth and disk, not what the model reads), so the b169 move to reduce-bulky-input-before-the-model-reads-it is undone
