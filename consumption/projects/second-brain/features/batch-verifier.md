---
type: feature
name: "A separate agent judges each batch, fix and merge repair"
project: second-brain
status: built
implemented_in: ["VERIFY.md", "scripts/workflows/lanes-ingest.js"]
governed_by:
  - {concept: independent-verifier, status: met, how: "Verifiers made none of the decisions and are measured against planted keys. On the brief without lenses, one run caught 18 to 20 of 20 easy plants in b160 (exp-verifier-one-vs-two) and 13 to 16 of 20 subtle plants in b150 with 0 false alarms (exp-verifier-subtle); 4 subtle plants (shifted hedges or scope, a sibling idea, a near-duplicate) escaped all four runs. The current VERIFY.md adds a scope lens and an attachment-and-duplicate lens: 0.90 of subtle plants on b150 and on a fresh b160 batch, 3 of the 4 escapes caught (exp-verifier-lenses, exp-verifier-lenses-fresh). On fresh b148 plants both the current brief and the brief before the scope narrowing caught 0.675 (exp-verifier-remeasure), so the 0.90 did not carry to a third batch; wording overstatements (\"every\", \"must never\") and near-duplicate new items escaped all four runs. A word-list code check for strengthened wording caught 2 of 12 held-out plants (exp-overstate-check), so it was not added. One verifying model family.", check: "./sb exp_verifiers review/runs/exp-verifier-subtle"}
  - {concept: grade-by-world-evidence, status: met, how: "The verifier judges the diff from the start commit to the ingest commit and reads files as of the end commit, not the log's description or the working tree.", check: "git show <end-commit>:<path>"}
  - {concept: grader-surfaces-uncertainty, status: met, how: "Unclear is a required verdict and must say what would settle it; a wrong correct is named the worse error.", check: "./sb batch vcount b165"}
  - {concept: separate-retrieval-from-use, status: met, how: "Wrong decisions are split into retrieval (never in candidates_checked) and use (checked, misjudged), among eight failure kinds.", check: "./sb measure"}
  - {concept: own-unchecked-output-compounds, status: met, how: "Fixer commits (fix-<B>) and merge repairs (m-<B>) are judged like batches the next round, so no store change goes unjudged.", check: "./sb batch vcount fix-b163"}
  - {concept: scope-model-reviewer-to-narrow-checks, status: met, how: "VERIFY.md names two checks beyond the open review: a scope lens (each qualifier the source places on a result, checked against the statement) and an attachment-and-duplicate lens (./sb find on each attach or new line for a better-fitting idea or an existing evidence item). Limits: one model family, two batches; the scope wording revised after the fresh run is unmeasured.", check: "./sb exp_verifiers review/runs/exp-verifier-lenses-fresh"}
  - {concept: remeasure-checker-on-change, status: partial, how: "The narrowed scope wording was re-measured on fresh b148 plants against the brief before it, plants held fixed (exp-verifier-remeasure): equal catch (0.675 both), fewer flags on clean lines (0.04 and 0.08 against 0.06 and 0.12). Re-measuring is still done by hand, not triggered by a change to VERIFY.md or the model.", check: "sources/runs/exp-verifier-remeasure.md"}
  - {concept: bind-check-to-hash, status: partial, how: "vmerge stamps each verdict with the commit and blob hash of the file it judged; batch fix lists every wrong verdict whose file changed after it was judged (in its output and commit message), so a fix made on text the verifier never saw is visible.", check: "scripts/batch.py"}
---
After each batch, fix commit and merge repair, verifiers that made none of the decisions judge every changed line from the diff and sources: correct, wrong (with a failure kind) or unclear; they also judge hub proposals and flag misses.

## Gaps
- bind-check-to-hash: a changed file is listed, not re-judged: its verdict is not voided and no verifier reruns on the new text.
- remeasure-checker-on-change: re-measuring is by hand; nothing triggers it when VERIFY.md or the model changes.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-16 f5: verifiers ran on b4 to b6; their findings fed PROCESS v2.2 and v2.3
- 2026-11-18 r1: re-modelled as built: covers fix and merge-repair commits; reads the end commit; self-correction moved to fix-lane, two-run merge to dual-verifier-merge
- 2026-11-18 r3: updated from today's runs and process changes (independent-verifier partial to met: re-measured on the current prompt in exp-verifier-one-vs-two and exp-verifier-subtle; escapes and one-model limit stated)
- 2026-11-19 r4: lenses added to VERIFY.md (exp-verifier-lenses, -fresh)
- 2026-11-21: exp-verifier-remeasure results
- 2026-11-22: exp-overstate-check result (check not adopted)
- 2026-11-22 r: scope-model-reviewer-to-narrow-checks check pointed at code that tests it (./sb exp_verifiers review/runs/exp-verifier-lenses-fresh)
- 2026-11-22 r: bind-check-to-hash: verdicts carry blob hashes and fix lists changed files; stays partial
