# Theme reading check (t2)

You check one refreshed theme reading, themes/<theme>.md, against the store as it is now. You did not write it. Read W/THEMES.md for the rules the reading must follow, then the reading, then every idea and evidence item it cites (concepts/, evidence/) and the pack review/themes/<theme>-pack.md.

Report each problem as one JSON line in review/themes/<theme>-recheck2.jsonl:
{"kind": one of "unsupported" (a claim no cited item supports), "contested-as-settled" (an idea or result with findings against or mixed presented as settled), "misstated" (a number, count, comparison or condition differs from the cited item), "overstated" (stronger than the idea's statement), "missing-signed" (a signed idea not cited or misrepresented), "missing-key" (a new idea of the theme, or a strong finding, left out where it decides something), "own-advice" (advice not from the store), "name" (project or person name outside Where our projects stand), "stale" (says something that was true before b167-b170 and is not now),
 "section", "quote" (verbatim from the reading, at most 30 words), "why" (with the cited file and its words), "fix" (the minimal change)}
Be strict: check every number and every "for/against/mixed" count against the files. Do not report style. Write only that file; use only $TMPDIR/check-<theme> for scratch; no git. Return the count by kind and the three most serious.
