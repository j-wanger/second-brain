---
type: feature
name: "Concept Atlas (reading and sign-off)"
project: second-brain
status: built
implemented_in: ["site/template.html", "scripts/build.py"]
governed_by:
  - {concept: derived-knowledge-checkable-against-origin, status: met, how: "Every idea and evidence sheet links to its source notes and their URLs, and to its Implementations lines.", check: "manual"}
  - {concept: write-provenance-gate, status: met, how: "Only the owner can write sign-off state and proposal decisions (isOwner in the page; database rule write: owner).", check: "Artifact capabilities"}
  - {concept: exceptions-retire-by-check, status: met, how: "The verifier chip shows only the latest verdict. A wrong verdict with a later f-<B> line reads repair recorded, not verified; it reads repair confirmed only when the batch's trusted completion status (completion.batch_status) confirms it at this build, and repair failed when the final-state check says so. Unclear stays unresolved; legacy batches have no final-state confirmation under this scheme.", check: "./sb build"}
  - {concept: score-final-state, status: met, how: "build.py sorts verdicts by batch and keys the item's state to the last one, not to any verdict ever given.", check: "./sb build"}
  - {concept: ask-before-acting-when-ambiguous, status: partial, how: "Unclear verdicts show as a chip, but no queue asks the owner the question that would settle them.", check: "none"}
  - {concept: knowledge-moves-between-layers, status: partial, how: "Ideas move up into sign-off and features cite them; nothing moves back down, and there is no disagree state to vote an idea down.", check: "none"}
---
A graph page of hubs, ideas, evidence, sources, projects and features, where the owner reads, signs off ideas and hubs, and accepts or rejects rewording proposals; state lives in the page database.

## Gaps
- ask-before-acting-when-ambiguous: unclear verdicts are shown, never put to the owner as a question.
- knowledge-moves-between-layers: Ideas move up into sign-off; nothing moves back down when no longer needed, and the owner cannot disagree with an idea.

## History
- 2026-11-16 s2: created from the process audit
- 2026-11-18 r1: re-modelled as built: Projects view, proposal cards, latest-verdict chips with fixed state; re-read flags moved to reread-on-counter-evidence
- 2026-11-25: verifier chips no longer say fixed on a fix line alone; labels come from the trusted completion status (repair recorded / failed final check / confirmed at this build). Answers to question cards show the card as answered (saved snapshot) or say the original wording was not captured. Decision sign-offs are stored under a database id with ~ for / and read back under decision:<theme>/<n>.
