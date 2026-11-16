---
type: feature
name: "A separate agent judges each batch"
project: second-brain
status: built
implemented_in: ["VERIFY.md"]
governed_by:
  - {concept: independent-verifier, status: partial, how: "Independent of the maker, but no labelled sample measures how often the verifier passes wrong work.", check: "none"}
  - {concept: grade-by-world-evidence, status: met, how: "The verifier judges the git diff of the store, not the log's description.", check: "VERIFY.md"}
  - {concept: grader-surfaces-uncertainty, status: met, how: "Unclear is a required option and must say what would settle it.", check: "VERIFY.md"}
  - {concept: separate-retrieval-from-use, status: met, how: "Wrong decisions are split into retrieval (never looked) and use (looked, misjudged), among others.", check: "./sb measure"}
  - {concept: self-correction-needs-external-signal, status: partial, how: "Verifier findings changed PROCESS.md twice (v2.2, v2.3) and lint once (bound format), by hand; no test shows the change helped.", check: "none"}
---
After each batch, a verifier agent that made none of the decisions judges every one from the files and sources, as correct, wrong (with a failure kind) or unclear.

## Gaps
- independent-verifier: Independent of the maker, but no labelled sample measures how often the verifier passes wrong work.
- self-correction-needs-external-signal: process changes from verifier findings are made by hand and never tested against the batch that prompted them.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-16 f5: verifiers ran on b4 to b6; their findings fed PROCESS v2.2 and v2.3
