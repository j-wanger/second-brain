---
type: feature
name: "A separate agent judges each batch, fix and merge repair"
project: second-brain
status: built
implemented_in: ["VERIFY.md", "scripts/workflows/lanes-ingest.js"]
governed_by:
  - {concept: independent-verifier, status: met, how: "Verifiers made none of the decisions and are measured against planted keys with the production prompt: one run caught 18 to 20 of 20 easy plants in b160 (exp-verifier-one-vs-two) and 13 to 16 of 20 subtle plants in b150 with 0 false alarms (exp-verifier-subtle). 4 subtle plants (shifted hedges or scope, a sibling idea, a near-duplicate) escaped all four runs. One batch per test, one verifying model.", check: "./sb exp_verifiers review/runs/exp-verifier-subtle"}
  - {concept: grade-by-world-evidence, status: met, how: "The verifier judges the diff from the start commit to the ingest commit and reads files as of the end commit, not the log's description or the working tree.", check: "git show <end-commit>:<path>"}
  - {concept: grader-surfaces-uncertainty, status: met, how: "Unclear is a required verdict and must say what would settle it; a wrong correct is named the worse error.", check: "./sb batch vcount b165"}
  - {concept: separate-retrieval-from-use, status: met, how: "Wrong decisions are split into retrieval (never in candidates_checked) and use (checked, misjudged), among eight failure kinds.", check: "./sb measure"}
  - {concept: own-unchecked-output-compounds, status: met, how: "Fixer commits (fix-<B>) and merge repairs (m-<B>) are judged like batches the next round, so no store change goes unjudged.", check: "./sb batch vcount fix-b163"}
  - {concept: bind-check-to-hash, status: partial, how: "Verdicts are tied to a named end commit, but each verify line carries no blob hash, so a later rewrite of the judged file does not void the verdict.", check: "none"}
---
After each batch, fix commit and merge repair, verifiers that made none of the decisions judge every changed line from the diff and sources: correct, wrong (with a failure kind) or unclear; they also judge hub proposals and flag misses.

## Gaps
- bind-check-to-hash: verify lines name no blob hash; a file rewritten after the verdict keeps the old verdict.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-16 f5: verifiers ran on b4 to b6; their findings fed PROCESS v2.2 and v2.3
- 2026-11-18 r1: re-modelled as built: covers fix and merge-repair commits; reads the end commit; self-correction moved to fix-lane, two-run merge to dual-verifier-merge
- 2026-11-18 r3: updated from today's runs and process changes (independent-verifier partial to met: re-measured on the current prompt in exp-verifier-one-vs-two and exp-verifier-subtle; escapes and one-model limit stated)
