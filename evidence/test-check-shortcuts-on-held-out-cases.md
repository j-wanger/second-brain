---
name: Admit each mechanical check shortcut only after testing it on held-out real cases
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Test each mechanical verification shortcut on held-out real cases before keeping it, and revert it when it gives false positives; one shortcut was reverted after 2 false positives in 18.

## Sources
- notes/items/arxiv-org-abs-2610-17724.md: code comments in the released verifier
- sources/repos/rsanayei__Sauron.md: code comments: artifact-existence routing agreed 23/23 with historical model verdicts and shipped; tool-argument routing disagreed on 2 of 18 and was reverted; agreement is against model verdicts, not human labels

## History
- 2026-11-16 b43: created from the Sauron evidence-first verifier paper
- 2026-11-18 b153: Sources line from the Sauron repo study; statement unchanged
