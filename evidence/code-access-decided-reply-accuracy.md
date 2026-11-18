---
name: A reply agent judged the developer right only while it could read the code
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
On paired cases differing only in whether the developer is right, a reply agent with sandbox tools removed still read the code through other tools (26 of 27 checks); with both code routes removed it fell to 19 of 27.

## Sources
- sources/repos/kodustech__kodus-ai.md: evals/conversation/README.md; 9 cases with invented code, model and run count not stated

## History
- 2026-11-18 b136: created from the kodus-ai repo study
