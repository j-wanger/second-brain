---
name: "An optimizer learns what good work means; withheld evaluation material stays withheld"
aliases: ["describe the work and its legitimate criteria", "withhold evaluation material"]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: gather-facts-blind-to-the-goal, type: borrows_from, why: "both withhold what would bend the work; there a preferred answer is withheld from a researcher, here held-out and confidential evaluation material is kept from an editor, while legitimate quality criteria may be shared"}
  - {to: regularize-search-moves, type: overlaps, why: "shared: both shape how a harness search edits; differs: that one limits edit count, noise and cost, this one what the editor is told"}
---
When a model edits a harness or prompt under search, tell it what good work means, including authorized quality criteria, while withholding held-out cases, answers and confidential evaluation detail through every context path. Measurement words are not banned as such.

## Implementations
- sources/repos/Infini-AI-Lab__hermit.md: Harness² fills its editor prompts with levers, yardstick, domain guidance and selection checks that describe the work, and refuses the words benchmark, evaluation, grader, rubric and score there (unmeasured)
- bound: sources/repos/chchenhui__frugalevo.md: FrugalEvo has a model read the evaluator before search and tell the strategist what it actually rewards, weights included, holding that guidance aimed at the nominal problem stalls when a term rewards something else (unmeasured)

## History
- 2026-11-17 f-b96: created (verifier b96, log 14058): b96's own store_gap said no idea covers keeping measurement framing out of an optimizer's prompts, which makes the outcome new; the line moved from regularize-search-moves; gather-facts-blind-to-the-goal checked as a parent and kept as a relation, since it hides the goal from fact-gathering, not the measurement from an editor
- 2026-11-17 b118: bound line from the FrugalEvo repo; statement unchanged
- 2026-11-18 b141: generic-grader-feedback-to-optimizer (technique) attached from the SkillOpt repo study; statement unchanged
- 2026-11-26 verification closeout: metadata aligned with the approved verification/2 (review/verification-2-metadata-2026-11-26.json): relation why (to gather-facts-blind-to-the-goal)
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/4 (sources/owner/2026-11-27-walkthrough-improving-the-harness-4-proposer-context.md; review/improving-the-harness-4-idea-rewordings-2026-11-27.md); aliases revised per improving-the-harness/4 (sources/owner/2026-11-27-walkthrough-improving-the-harness-4-proposer-context.md; review/improving-the-harness-4-metadata-2026-11-27.json); relation why (to gather-facts-blind-to-the-goal) revised per improving-the-harness/4 (sources/owner/2026-11-27-walkthrough-improving-the-harness-4-proposer-context.md; review/improving-the-harness-4-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
