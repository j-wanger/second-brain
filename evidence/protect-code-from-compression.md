---
name: Do not compress recent code, or any code when the user asks for analysis
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Never compress code in the last 4 messages, and protect all code when the latest user message signals analysis intent, such as analyze, review, fix or debug.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: content_router.py and wiki/LIMITATIONS.md; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
