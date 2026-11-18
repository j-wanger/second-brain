---
name: Take confidence from outcome records, not the model's stated number
aliases: [stated confidence, verbalized confidence, calibration table]
kind: principle
parent: grade-by-world-evidence
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: checks-judged-by-action, type: borrows_from, why: "both rate a model output by its recorded outcomes rather than by what it says about itself"}
status: dropped
demoted_to: confidence-from-outcome-records
---
Applied to confidence: a model's stated confidence is a plausible next token, not a measurement. Assign confidence by a rule over observable signals, checked against recorded outcomes, and never gate on the stated number.

## Implementations
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: symptoms of a stated number: resampling changes it, asking "are you sure?" moves it with no new information, and the model's own earlier text pulls it up (illustrative, unmeasured)
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: calibration alone is not enough, since always giving the base rate is calibrated but useless; good scores are calibrated and spread out
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: never accept a model-stated confidence or severity number as a gate input; a gate reads deterministic signals or a records-derived rate (the note's rule)
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: repeated-run agreement is one signal to be graded, not truth, since runs can agree and be wrong
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: an HN comment: logprobs say how confident the model is, not how confident you should be
- bound: notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: HN commenters say small 3-5 level rubrics work for some people (unmeasured)
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: one commenter would not ship rubric scores from a hosted model that can change underneath (unmeasured)

## History
- 2026-11-16 b66: created from the post on asking an LLM for confidence, as a child of grade-by-world-evidence (a stated confidence is the maker's report); no idea covered calibration against outcomes
- 2026-11-17 f-b66: rumple bound replaced by the source's real counterpoint, small 3-5 level rubrics working for some, and the hosted-model caution kept as a plain line (verifier b66, log 10241); statement unchanged
- 2026-11-17 b83: severity-judge-near-random (evidence+) attached from Greptile; statement unchanged
- 2026-11-18 b149: post-run-confidence-over-full-trace (technique) attached from the HAL harness repo study; statement unchanged
- 2026-11-18 c: demoted to technique confidence-from-outcome-records on grade-by-world-evidence: 'never gate on the stated number' and 'assign confidence by a rule over observable signals' carry out grade-by-world-evidence's decision that 'the agent's words are the maker's report' and count 'only as a last resort'.
