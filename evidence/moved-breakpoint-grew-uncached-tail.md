---
name: Moving the cache breakpoint to keep one read uncached grew the uncached tail
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
Moving the trailing cache breakpoint in front of a held file read, to keep it out of the cache, grew one 13-request hold's uncached tail from ~3.9K to ~14.6K tokens per request, to save one cache write.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: read_maturation.py; a single observed hold in one client

## History
- 2026-11-17 b130: created from the headroom repo study
