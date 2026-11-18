---
name: "Take confidence from outcome records, not the model's stated number"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
cap_exempt: "2026-11-18 set on main: demoted idea confidence-from-outcome-records, its lines kept verbatim"
---
A model's stated confidence is a plausible next token, not a measurement. Assign confidence by a rule over observable signals, checked against recorded outcomes, and never gate on the stated number.

## Sources

- bound: notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: HN commenters say small 3-5 level rubrics work for some people (unmeasured)
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: an HN comment: logprobs say how confident the model is, not how confident you should be
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: one commenter would not ship rubric scores from a hosted model that can change underneath (unmeasured)
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: repeated-run agreement is one signal to be graded, not truth, since runs can agree and be wrong
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: calibration alone is not enough, since always giving the base rate is calibrated but useless; good scores are calibrated and spread out
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: never accept a model-stated confidence or severity number as a gate input; a gate reads deterministic signals or a records-derived rate (the note's rule)
- notes/items/rumple-github-io-blog-2026-10-20-asking-llm-for-confidence-html.md: symptoms of a stated number: resampling changes it, asking "are you sure?" moves it with no new information, and the model's own earlier text pulls it up (illustrative, unmeasured)
## History
- 2026-11-18 c: demoted from idea confidence-from-outcome-records: 'never gate on the stated number' and 'assign confidence by a rule over observable signals' carry out grade-by-world-evidence's decision that 'the agent's words are the maker's report' and count 'only as a last resort'.
