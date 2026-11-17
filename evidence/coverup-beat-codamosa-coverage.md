---
name: A coverage-guided model loop beat a search-plus-model generator on coverage
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
With gpt-4o, a model loop that targets uncovered code and re-prompts on failures reached 60% line and branch coverage against 45% for CodaMosa, which calls a model only on search plateaus.

## Sources
- notes/items/gh-plasma-umass-coverup.md: CoverUp paper results via repo note; coverage only, one temperature-0 run per configuration, no sign test; about $399 for a 4-hour run

## History
- 2026-11-16 f-b57: created (verifier b57, missed item): the extractor listed CoverUp's head-to-head against CodaMosa and the resolver stored it nowhere; placed beside model-on-plateau-raised-coverage
