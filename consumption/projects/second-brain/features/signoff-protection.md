---
type: feature
name: "Signed-off text cannot change silently; rewordings go to the owner"
project: second-brain
status: built
implemented_in: ["consumption/agreed.json", "scripts/lint.py", "scripts/propose.py", "scripts/batch.py", "review/rewording-proposals.jsonl"]
governed_by:
  - {concept: bind-check-to-hash, status: met, how: "Sign-off is bound to the exact statement text; lint errors on any change to a signed statement, and the Atlas shows a reworded one as reset.", check: "scripts/lint.py"}
  - {concept: restraint-needs-a-missing-permission, status: met, how: "An agent's reword of signed text is a lint error, and a lane not closed clean is refused at merge; the only path is ./sb propose, which the owner decides.", check: "./sb measure"}
  - {concept: write-provenance-gate, status: met, how: "Only the owner's Atlas decisions change signed text: batch pull applies accepted proposals by code and logs before and after.", check: "scripts/batch.py"}
  - {concept: propagate-invalidation, status: met, how: "When a signed idea is reworded, lint warns its signed children and governed features, and marks STALE the evidence attached to it and the applies lines citing it.", check: "scripts/lint.py"}
  - {concept: drop-stale-before-exposure, status: partial, how: "agreed.json is pulled from the Atlas at the start of each round, before lanes are cut, and a failed pull stops the run unless it is told to continue (staleSignoffsOk, recorded on the round); a sign-off made during a round is unseen until the next.", check: "scripts/workflows/lanes-ingest.js"}
  - {concept: review-only-the-anomalies, status: partial, how: "Agents file a rewording only to correct, widen or dispute, and proposals for one idea merge into one card; the correction-not-nuance rule is a brief rule, not code.", check: "scripts/propose.py"}
---
A copy of the sign-off state lets code fail any change to a signed statement. Agents instead file a minimal rewording with ./sb propose; the owner accepts or rejects it in the Atlas, and code applies accepted ones.

## Gaps
- drop-stale-before-exposure: a sign-off made during a round is unseen until the next round.
- review-only-the-anomalies: whether a proposal is a correction rather than a nuance is judged by agents, not checked.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: reword is now a lint error; rewording proposals (propose.py, batch pull) and per-round sign-off pull added
- 2026-11-22 r: propagate-invalidation partial to met: attached evidence and applies lines now flagged
- 2026-11-22 r: drop-stale-before-exposure: failed pull now stops the run; stays partial
- 2026-11-25: batch pull replaces the sign-off cache and proposal decisions only from a complete Atlas snapshot (export.json with matching collection counts; review/atlas-pulls/README.md); a partial export is refused and changes nothing. Owner answers to question cards are pulled into review/owner-answers.jsonl and flat owner sources; withdrawals only from a complete snapshot.
