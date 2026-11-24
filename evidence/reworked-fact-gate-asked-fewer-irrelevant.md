---
name: "A reworked fact-forcing gate asked far fewer irrelevant questions on replay"
kind: finding
attached_to:
  - {to: fact-forcing-first-touch-gate, as: evidence+}
---
Replaying 184 labelled hook calls from 20 scenarios, a reworked fact-forcing gate asked 2 irrelevant questions against 187 for the earlier version, missed 1 warranted question against 57, and used 25633 vs 27796 estimated denial tokens.

## Sources
- sources/repos/affaan-m__ECC.md: synthetic corpus, labels by the corpus author with the design in mind; measures which questions are asked, not whether agents behave better

## History
- 2026-11-23 b177: created from ECC note item 20 (measurement lens)
