---
name: In Google's ML-suggested review edits, some reviewers objected to author-only edits and wanted to preview them
kind: finding
attached_to:
  - {to: show-machine-fix-to-who-acts, as: evidence-}
---
In Google's ML-suggested review edits, showing edits only to the author was a pitfall: reviewers uncomfortable with the model interpreting their comment wanted previews, so V2 showed each edit to the reviewer while typing; reviewers approved about half.

## Sources
- sources/web/storage-googleapis-com-gweb-research2023-media-pubtools-7525-pdf.md: ICSE-SEIP 2024; with the reviewer as filter, V2 minimum precision dropped to 40% from 50%; authors apply an ML edit to 7.5% of reviewer comments; review time with the reviewer shown edits not reported

## History
- 2026-11-24 b188: created from Google's code-review ML edits paper, against show-machine-fix-to-who-acts
- 2026-11-24 f-b188: name and statement narrowed to the reviewers the source names (verifier b188, log 23575): the source attributes the preview wish only to reviewers uncomfortable with the model interpreting their comment, not reviewers at large
