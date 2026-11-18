---
name: An index of 110 docs fit in about 3,400 tokens
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A one-line-per-doc index generated from summary front matter compressed a tree of about 110 docs to about 3,400 tokens in the always-loaded file, against an eager load the authors put at 2,000 tokens per doc.

## Sources
- sources/repos/jeduden__mdsmith.md: docs/guides/progressive-disclosure.md; the authors' estimate, no task outcome measured

## History
- 2026-11-17 b133: created from the mdsmith repo study
