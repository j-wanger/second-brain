# Fix round for v3 readings (2026-11-19)

For each theme you are given: apply the accuracy check (review/themes/<theme>-check3.jsonl) and the outside fit review (review/themes/astra/<theme>-v3.json: top_changes, low-scoring criteria).
- Accuracy problems: read the cited files; apply the minimal fix if the checker is right; if not, keep the text and say why.
- A signed idea is never demoted below an unsigned one: if two pull against each other, the signed one is the default and the other goes to Changes when or Tensions.
- The owner's cost-of-error lens frames the "Where being wrong costs most" section; it is not a tiebreaker between ideas inside the Strategy unless an idea in the store says so.
- Fit changes: apply those that sharpen a decision (a real branching "Changes when"; each trial stating the result that would change the default; cost tiers that match the cited evidence). Do not add detail, counts or study lists to satisfy them.
- Keep v3 limits (THEMES.md; lint checks). Append "- 2026-11-19 t3b: fixes from the accuracy check and the outside fit review".
Write only your theme files; use only $TMPDIR/fix3-<theme> for scratch; no git. Run ./sb lint: 0 errors in your files. Return per theme: applied, declined with reason, word counts.
