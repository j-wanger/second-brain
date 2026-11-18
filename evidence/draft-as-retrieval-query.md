---
name: Retrieve again with the model's first draft as the query
kind: technique
attached_to:
  - {to: memory-index-retrieve-read, as: technique}
---
For repository code completion, generate a first draft, splice it into the file at the completion point, and use that window as the query for a second retrieval and generation pass.

## Sources
- sources/repos/microsoft__CodeT.md: RepoCoder make_window.py and run_pipeline.py; the README's gain over single-pass retrieval is stated without a named metric

## History
- 2026-11-18 b140: created from the CodeT/RepoCoder repo study
