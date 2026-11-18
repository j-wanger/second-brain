---
name: Full summarizer input did not guarantee exact recall
kind: finding
attached_to:
  - {to: compaction-carries-the-next-action, as: evidence+}
---
A plaintext compaction kept only the first 2000 characters of each tool result, so exact values never reached its summarizer; an alternative that sent the full history still failed to recall five of those values.

## Sources
- sources/repos/narumiruna__pi-extensions.md: same single case; responses cannot separate checkpoint loss from recall failure

## History
- 2026-11-18 b143: created from the pi-extensions repo study
