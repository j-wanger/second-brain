---
name: A test-weakening checker's findings were mostly accurate but only a third worth a look
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Over 21,760 merged commits from 15 repos, a deterministic test-weakening checker flagged 1.3-1.4%, agent and human alike; in a blind review of 54 findings, 80% were factually accurate and 33% were worth a look.

## Sources
- notes/items/gh-tranhuuhuy297-narc.md: narc docs/real-world.md; its 100% on 1,419 self-written cases is a training-set number; no live-hook measurement

## History
- 2026-11-17 b75: created from narc
