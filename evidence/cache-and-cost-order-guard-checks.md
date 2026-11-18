---
name: Cache detector calls and run cheap rule conditions first
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Memoize expensive detector calls by function and arguments across policy runs, and sort each rule's conditions by estimated cost, such as 2.0 for the injection classifier, so cheap checks short-circuit first.

## Sources
- sources/repos/invariantlabs-ai__invariant.md: function_cache.py and language/optimizer.py; the sort is optional

## History
- 2026-11-17 b132: created from the Invariant Guardrails repository
