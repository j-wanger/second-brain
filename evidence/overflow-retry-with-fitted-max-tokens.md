---
name: On context overflow, retry once with output that fits
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
On a context-overflow error, parse the token counts and retry once with max output tokens set to the remaining space minus 100; with under 1024 tokens left, return an in-band message telling the user to compact or clear.

## Sources
- sources/repos/allenai__sera-cli.md: src/sera/main.py overflow handling

## History
- 2026-11-17 b112: created from the sera-cli repo study
