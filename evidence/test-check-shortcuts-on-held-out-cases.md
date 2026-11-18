---
name: Admit each mechanical check shortcut only after testing it on held-out real cases
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Test each mechanical verification shortcut on held-out real cases before keeping it, and revert it when it gives false positives; one shortcut was reverted after 2 false positives in 18.

## Sources
- notes/items/arxiv-org-abs-2610-17724.md: code comments in the released verifier
- sources/repos/rsanayei__Sauron.md: evidence_store.py code comments record each shortcut's held-out check and whether it shipped or was reverted

## History
- 2026-11-16 b43: created from the Sauron evidence-first verifier paper
- 2026-11-18 b153: Sources line from the Sauron repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20386): the shortcuts' measured agreement moved off the rsanayei__Sauron Sources line into its own finding, held-out-shortcut-agreement-23-and-18, per the 2026-11-17 owner ruling; statement unchanged
