---
name: Edit tools get back only private values already in the target file
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
When restoring real values into an edit or write tool call, restore locators fully but content only for values that already exist in the target file, so the agent cannot write new private data into source or fixtures.

## Sources
- sources/repos/lemonadesaltbagel__veil.md: docs/DESIGN.md preserve mode for Edit, MultiEdit, Write, NotebookEdit and apply_patch; restored values are spelled for the file's language (unmeasured)

## History
- 2026-11-18 b138: created from the veil repo study
