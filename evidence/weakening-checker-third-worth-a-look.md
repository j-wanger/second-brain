---
name: A test-weakening checker's findings were mostly accurate but only a third worth a look
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Over 21,760 merged commits from 15 repos, a deterministic test-weakening checker flagged 1.3-1.4%, agent and human alike; in a blind review of 54 findings, 80% were factually accurate and 33% were worth a look.

## Sources
- notes/items/gh-tranhuuhuy297-narc.md: narc docs/real-world.md; its 100% on 1,419 self-written cases is a training-set number; no live-hook measurement
- sources/repos/tranhuuhuy297__narc.md: docs/real-world.md: 1.5% vs 1.6% in a second run; assertion-weakened had 6 of 8 sampled findings wrong; merged history filters out in-session shortcuts

## History
- 2026-11-17 b75: created from narc
- 2026-11-18 b160: Sources line from the narc repo study; statement unchanged
