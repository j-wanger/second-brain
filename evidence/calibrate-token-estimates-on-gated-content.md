---
name: "Calibrate a token threshold on the content it gates"
kind: technique
attached_to:
  - {to: one-fullness-measure-for-context-actions, as: technique}
---
A generic characters-per-token rule miscounts structured output such as numbered file reads. Measure tokens per unit on real samples of the content a threshold will gate before setting it.

## Sources
- sources/repos/YawLabs__ctxlint.md: ctxlint sets its large-read threshold in lines from tokens per line measured on a real transcript corpus, through the finding read-output-tokens-per-line
- bound: sources/repos/ccusage__ccusage.md: for usage and cost accounting, ccusage estimates nothing from text length, since a transcript hides tokenizer behaviour, system context, cached input and tool-call overhead; it reports only recorded token counts (unmeasured)
- sources/repos/dripston__seatbelt.md: a context-depth threshold is set on a fixed 4 characters per token from transcript size, called adequate for a threshold decision but not exact (the case to avoid)
- sources/repos/jeduden__mdsmith.md: the token-budget guide says budgets are exact only with the target model's tokenizer; a words-based heuristic is fast but needs its factor adjusted for code-heavy files (unmeasured)

## History
- 2026-11-18 c: demoted from idea calibrate-token-estimates-on-gated-content: Refines how the fullness measure is built: 'measure tokens per unit on real samples of the content a threshold will gate' is a specific check on the 'one shared measure' that 'every mechanism that reacts to context fullness' reads.
