---
name: Report only what the change introduced, and require a reason to waive
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Diff-based rules report only patterns the change introduced, so moved or reformatted code stays quiet; a waiver must carry a written reason, and a waiver without one is ignored and flagged.

## Sources
- notes/items/gh-tranhuuhuy297-narc.md: narc rulekit.Introduced and narc:allow waivers

## History
- 2026-11-17 b75: created from narc
