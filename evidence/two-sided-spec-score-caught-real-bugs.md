---
name: "A two-sided spec score was claimed to match human labels"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
A spec score combining acceptance of all correct behaviour with rejection of buggy behaviour was claimed to agree with human labels, and generated postconditions caught 64 historical Defects4J bugs.

## Sources
- notes/items/gh-microsoft-intent-formalization.md: intent-formalization abstract claim only; tables not read
- notes/items/arxiv-org-abs-2310-01831.md: Sec 4: postconditions passing the fixed version and failing the buggy one caught 64 of 525 Defects4J bugs; pipeline code not public

## History
- 2026-11-16 b28: created, from intent-formalization
- 2026-11-16 b55: Sources line added, from the nl2postcond paper note
