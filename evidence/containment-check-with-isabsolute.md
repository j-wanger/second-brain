---
name: Check containment with an isAbsolute guard
kind: technique
attached_to:
  - {to: pass-on-one-platform-not-another, as: technique}
---
Test whether a file lies under a base as rel === ".." or rel starts with ".." plus the separator, or isAbsolute(rel), where rel is the relative path; one line covers the cross-drive and ..file cases.

## Sources
- notes/items/gh-eslint-rewrite-pull-59.md: the note's form, already used in shipped code it read; ESLint itself vendored a path library and a namespaced-path regex instead

## History
- 2026-11-17 b77: created from ESLint rewrite PR 59
