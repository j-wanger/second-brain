---
repo: garrytan__gbrain
lens: removal
---
## Items

### finding: Dropped a boolean contradicts verdict from an LLM judge that treated every claim as timeless; ~60% of residual HIGH findings were temporal false positives. Replaced by a six-member verdict taxonomy plus page dates in the prompt (the case to avoid)
file: `CHANGELOG.md`
> `gbrain eval suspected-contradictions` used to treat every claim as timeless. On a brain with conversation transcripts, dated meeting pages, evolving takes, and historical entity records, that meant ~60% of residual HIGH findings were temporal false positives: a status change recorded as "trial" in April and "confirmed" in May got flagged as a contradiction; a role transition recorded in 2017 vs. an updated role in 2025 got flagged.
file: `CHANGELOG.md`
> The judge now sees the page-level `effective_date` for each chunk via a `(from: YYYY-MM-DD)` tag in the prompt, and it classifies into a six-member verdict taxonomy instead of `contradicts: true/false`.
file: `CHANGELOG.md`
> - `JudgeVerdict.contradicts: boolean` replaced with `verdict: Verdict` (6-member union).
limits: none stated (one user's brain; sample size not given)
