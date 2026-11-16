---
name: A gate that took its allowed skips from the router missed 41 days of skipped tests
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
A new Windows-tests flag was left unset in a CI router's untested non-PR fallback, so pushes to main ran no Windows tests for 41 days. The required check accepted it, because its allowed skips came from the same router.

## Sources
- notes/items/gh-python-cpython-blob-main-tools-build-compute-changes-py.md: CPython PRs 128450 and 131702; one repository

## History
- 2026-11-16 b38: created from CPython's CI change router
