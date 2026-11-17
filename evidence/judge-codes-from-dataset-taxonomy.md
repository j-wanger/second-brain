---
name: Build the judge's code list from the dataset's own taxonomy file
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Build the error-mode list in a judge's prompt at run time from the taxonomy file shipped with the labelled data, so every code the prompt offers is one the labels can carry, with no second numbering.

## Sources
- sources/repos/ag2ai__whowhen_pro.md: whowhen_eval/prompts.py; the parser accepts only those codes (unmeasured)

## History
- 2026-11-17 b110: created from the Who&When Pro repo study
