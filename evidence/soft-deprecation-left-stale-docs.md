---
name: A soft-deprecated feature kept its code, and its kept docs went wrong
kind: finding
attached_to:
  - {to: hand-notes-hold-what-rarely-changes, as: evidence+}
---
Removing a retrieval feature from defaults and docs only left about 10,600 lines of its code and tests in place; eleven months later the preserved legacy docs page stated defaults the code contradicts.

## Sources
- notes/items/docs-continue-dev-reference-deprecated-codebase.md: page says nFinal 5 and nRetrieve 25; retrieval.ts computes them from context length; one project, an observation

## History
- 2026-11-16 b59: created from Continue's deprecated @Codebase page
