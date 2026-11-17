---
name: Return human review as escaped, parseable line-anchored records
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Write each review annotation as a markdown record, a '## path:line (type)' header then the comment, sorted; indent body lines starting '## ' so a header-splitting parser cannot be fooled, and keep a parser for the inverse.

## Sources
- notes/items/gh-umputun-revdiff.md: revdiff app/annotation/store.go FormatOutput and parse.go

## History
- 2026-11-17 b75: created from revdiff
