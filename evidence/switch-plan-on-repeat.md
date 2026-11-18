---
name: Switch to another plan when code or error repeats
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
After a failed run, compare the code and error string with every earlier attempt under this plan; an exact match on either means the plan is stuck: move to the next plan and clear the history, with no model call.

## Sources
- notes/items/arxiv-org-abs-2409-05001.md: decide_direction.py

## History
- 2026-11-16 b49: created from PairCoder
- 2026-11-18 b144: Sources line from the PairCoder repo
- 2026-11-18 f-b144: nju-websoft__PairCoder line removed (verifier b144, log 19499): the paper-note line already cites decide_direction.py; a paper and its own repo, or a second study of one repository, is not a second source
