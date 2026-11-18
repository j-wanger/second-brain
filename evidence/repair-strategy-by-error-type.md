---
name: Label each failed run's error type and repair to fit it
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Label each test run as pass, runtime error, wrong answer or time limit exceeded, and write a repair strategy fitted to that error type before the next attempt.

## Sources
- notes/items/arxiv-org-abs-2409-05001.md: Sec 3.3; per-type tailoring not isolated

## History
- 2026-11-16 b49: created from PairCoder
- 2026-11-18 b144: Sources line from the PairCoder repo
- 2026-11-18 f-b144: nju-websoft__PairCoder line removed (verifier b144, log 19498): the PairCoder paper line already sources this technique from the same system; a paper and its own repo, or a second study of one repository, is not a second source
