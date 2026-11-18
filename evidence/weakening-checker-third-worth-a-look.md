---
name: A test-weakening checker's findings were mostly accurate but only a third worth a look
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
  - {to: holdout-matches-the-claim, as: evidence+}
---
Over 21,760 merged commits from 15 repos, a deterministic test-weakening checker flagged 1.3-1.4%, agent and human alike; in a blind review of 54 findings, 80% were factually accurate and 33% were worth a look.

## Sources
- notes/items/gh-tranhuuhuy297-narc.md: narc docs/real-world.md; its 100% on 1,419 self-written cases is a training-set number; no live-hook measurement

## History
- 2026-11-17 b75: created from narc
- 2026-11-18 b160: Sources line from the narc repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21352): sources/repos/tranhuuhuy297__narc.md line removed: the finding already rests on the same docs/real-world.md via notes/items/gh-tranhuuhuy297-narc.md (logs 21352, 21353 wrote one line); a second study of one repository is not a second source; statement unchanged
- 2026-11-18 f-fix-b163: attached as evidence+ to holdout-matches-the-claim (verifier fix-b163, log 21959), in place of the dropped author-corpus-perfect-real-history-not; statement unchanged
