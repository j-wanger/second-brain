# Theme reading check (v3)

You check one theme reading (themes/<theme>.md, or themes/map.md) that you did not write. Read THEMES.md (v3 format and rules), review/themes/astra/INTENTS.md (what readings are for), themes/map.md (decision ownership), the reading, and every idea and evidence item it cites (concepts/, evidence/), plus review/themes/<theme>-pack.md.

Report each problem as one JSON line in review/themes/<theme>-check3.jsonl:
{"kind": one of
   "misstated" (a claim differs from the cited item), "overstated" (stronger than the idea's statement), "unsupported" (no cited item supports it), "own-advice" (advice not from the store or the owner's intents), "missing-signed" (a signed idea of the theme not cited or misrepresented), "settled-without-condition" (an idea with findings against stated with no limiting condition and no link to the limit: a link or a "Changes when" is enough; do not ask for counts or lists),
   "not-a-decision" (a Strategy ### section with no clear default, why, or changing condition), "inventory" (study-by-study detail or repeated caveats where a link would do), "wrong-owner" (a decision the map gives to another theme), "cost-ranking" (the cost section misranks a mistake against the cited evidence), "trial" (a trial in What to try next that would not change a default, or is not grounded in a gap or contested idea),
 "section", "quote" (verbatim, at most 30 words), "why" (with the cited file and its words), "fix" (the minimal change)}
Accuracy is not served by adding detail: never ask for counts, study lists or caveats that a link already carries. Be strict on facts and on fit. Write only that file; use only $TMPDIR/check3-<theme> for scratch; no git. Return the count by kind and the three most serious.
