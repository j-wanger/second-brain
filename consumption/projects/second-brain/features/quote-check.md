---
type: feature
name: "Every decision quotes its source, every number is in it"
project: second-brain
status: built
implemented_in: ["scripts/log.py", "scripts/lint.py"]
governed_by:
  - {concept: quote-bound-judgment, status: met, how: "./sb log refuses a new, refine, partial or attach line whose quote is not verbatim in the note; lint rechecks b-, f- and m- lines (f- and m- when they carry a quote; 1,640 of 1,640 passed), extractor quotes for the batch (18,134 of 18,134 passed), and warns on a verifier quote found in neither the source, the store nor the log (about 2% of verifier quotes, mostly spans joined with ellipses).", check: "./sb lint_selftest"}
  - {concept: derived-knowledge-checkable-against-origin, status: partial, how: "Decisions trace to the note, the note to a URL; every number in an evidence statement and in every Implementations or Sources line must appear in its note (errors on new lines, warnings on 18 older ones; section and table numbers skipped). The research note itself is never checked against the original.", check: "./sb lint_selftest"}
  - {concept: raw-value-summary-key, status: met, how: "The log keeps the raw source words beside each decision, so a summary in the store leads back to the text that supports it.", check: "./sb log"}
---
Each new, refine, partial and attach decision carries a verbatim quote from its source, checked by code when the line is written; every number in an evidence statement must appear in its source notes.

## Gaps
- derived-knowledge-checkable-against-origin: the note itself is never checked against the original paper or repository.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: write-time quote check in ./sb log, number check on evidence statements; gaps on verifier, extract and f-/m- quotes
- 2026-11-22 r: quote-bound-judgment partial to met: lint checks fix, merge, extractor and verifier quotes
- 2026-11-22 r: derived-knowledge-checkable-against-origin: number check extended to Implementations and Sources lines; stays partial
