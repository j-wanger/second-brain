---
name: No retry window cleared a hold the test itself caused
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
A test's folder removal kept failing on Windows under retries; the real cause was the test's own process working directory inside the folder, and no retry window cleared it.

## Sources
- notes/items/gh-golang-go-blob-master-src-testing-testing-go.md: recorded in one test file the note read; Go's comment says the same of real holds

## History
- 2026-11-16 b36: created from Go testing.removeAll
