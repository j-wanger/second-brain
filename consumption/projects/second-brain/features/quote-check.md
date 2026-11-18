---
type: feature
name: "Every decision quotes its source, every number is in it"
project: second-brain
status: built
implemented_in: ["scripts/log.py", "scripts/lint.py"]
governed_by:
  - {concept: quote-bound-judgment, status: partial, how: "./sb log refuses a new, refine, partial or attach line whose quote is not verbatim in the note, and lint rechecks b-batch lines; verifier and extractor quotes are never checked, and lint skips f- and m- lines.", check: "./sb log"}
  - {concept: derived-knowledge-checkable-against-origin, status: partial, how: "Decisions trace to the note, the note to a URL, and every number in an evidence statement must appear in its notes (strict from b7); the research note itself is never checked against the original, and Implementations lines get no number check.", check: "scripts/lint.py"}
  - {concept: raw-value-summary-key, status: met, how: "The log keeps the raw source words beside each decision, so a summary in the store leads back to the text that supports it.", check: "./sb log"}
---
Each new, refine, partial and attach decision carries a verbatim quote from its source, checked by code when the line is written; every number in an evidence statement must appear in its source notes.

## Gaps
- quote-bound-judgment: verifier quotes, extractor quotes, and the lint recheck of f- and m- lines are not covered.
- derived-knowledge-checkable-against-origin: Decisions trace to the note, and the note to a URL; the note itself is never checked against the original.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: write-time quote check in ./sb log, number check on evidence statements; gaps on verifier, extract and f-/m- quotes
