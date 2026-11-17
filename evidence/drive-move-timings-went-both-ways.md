---
name: A runner drive move sped one step and slowed another
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Moving standard Windows runners to the D: drive gave mixed timings in one change: one step slowed from 4m12s to 6m7s while another sped from 6m44s to 5m35s, so a single comparison cannot support an "as fast or faster" claim.

## Sources
- notes/items/gh-astral-sh-uv-blob-main-github-workflows-setup-dev-drive-ps1.md: uv PR #10180, single-run timings; the script's comment still calls D: as fast or faster

## History
- 2026-11-17 b77: created from uv's setup-dev-drive script
