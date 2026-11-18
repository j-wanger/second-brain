---
name: "Count a catch only from an assertion failure"
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Count a test as catching a bug, as a kill or a reproduction, only when an assertion fails. A test that is absent, fails to import or crashes goes to its own bucket; otherwise a crash scores as a catch.

## Sources
- notes/items/gh-logic-star-ai-swt-bench.md: SWT-Bench counts a test absent before the fix as failing, so one that cannot import on buggy code scores fail-to-pass
- notes/items/gh-mizchi-mutator.md: mutator's classify.ts counts a test file that fails to load as a kill (the case to avoid)
- notes/items/gh-stamp-project-pitest-descartes.md: Descartes note: a stub that throws on misuse can look like a kill (inferred)
- notes/items/gh-betterleaks-betterleaks-issues-347.md: the note's inference: a test ledger records a crashed run as did not run, its own state, not as a kill
- notes/items/arxiv-org-abs-2610-32548.md: ObligBench: only an assertion failure kills; a crash scores 0
- notes/items/gh-deepsoftwareanalytics-swe-factory.md: an import crash fails every mutant
- notes/items/arxiv-org-abs-2412-14308.md: RLSQM note: flag setup-only tests that crash on mutants (inferred)
- sources/repos/dagoSte__squadra.md: challenge.py counts a fix matched only when the original fails by assertion with exit 1 and the remedy and a positive control pass; import errors, missing files and timeouts are instrument errors
- sources/repos/logic-star-ai__swt-bench.md: SWT-Bench reproduction-script mode scores a script failed on any nonzero exit code, so a crash counts as failing (the case to avoid)
- sources/repos/rabbit0v0__Beyond-Coverage-and-Mutation-A-Blind-Spot-Analysis-of-LLM-Generated-Unit-Tests.md: docs/custom_assertion_mutation_operator_table.md; an assertion failure scores 1.0, an uncaught non-assertion exception or crash 0.0 and stays in the denominator, and missing failure evidence is excluded rather than guessed

## History
- 2026-11-16 b28: created, from the SWT-Bench repo
- 2026-11-16 b28: Sources line added, from mutator
- 2026-11-16 b28: Sources line added, from Descartes
- 2026-11-16 b44: Sources line added from betterleaks issue 347
- 2026-11-16 b56: Sources line from ObligBench; statement unchanged
- 2026-11-16 b68: Sources line from SWE-Factory
- 2026-11-16 b70: Sources line added, from RLSQM
- 2026-11-17 b121: Sources line from the Squadra repo study
- 2026-11-18 b139: Sources line from the SWT-Bench repo study
- 2026-11-18 b151: Sources line from the Beyond Coverage and Mutation repo study; statement unchanged
