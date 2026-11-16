---
name: Regularize how a harness search moves, not what it may edit
aliases: [regularized self-improvement, RRSI]
kind: pattern
parent: null
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: many-comparisons-inflate-the-best, type: overlaps, why: "shared: accepting gains inside noise promotes chance wins; differs: this constrains each step of the search (edit count, cost, removal), not only the final pick"}
  - {to: holdout-matches-the-claim, type: supports, why: "the overfitting it guards against shows only on data the search never saw"}
---
A harness search can climb its evolve set while out-of-distribution gains shrink. Keep the edit space open but regulate how the search moves: few edits per candidate, no gain accepted inside run-to-run noise, no added cost without gain.

## Implementations
- notes/items/gh-google-research-rrsi.md: RRSI drafts two candidates per round in git worktrees, screens them, scores both on the full evolve set and fast-forwards to an admissible winner; the incumbent is always a commit
- notes/items/gh-human-agent-society-reef.md: a publish rule of wins minus losses above a margin has no error control and will promote noise on small task sets (unmeasured; the case to avoid)
- bound: notes/items/gh-jennyzzt-dgm.md: letting the agent rewrite its whole harness drives both cost and objective hacking; a bounded edit space keeps runs comparable and cheap (unmeasured)
- notes/items/gh-microsoft-skillopt.md: a cap on edits per step (default 4, decaying to 2) works like a learning rate; surplus edits are ranked and the top ones kept (unmeasured)
- notes/items/gh-microsoft-skillopt.md: the gate accepts any strictly higher mean on a small selection split, with no significance test (the note's judgement; the case to avoid)
- +9 more like these, each the note's judgement and the case to avoid: notes/items/gh-stanford-iris-lab-meta-harness.md; notes/items/gh-proteus-evolve-proteus.md (ties accepted, no test, unpaired); notes/items/gh-quqxui-rsi-flow.md (summed gain over a threshold, no test); notes/items/gh-simple-agent-lab-rsihub.md (non-decreasing gate on a small split, no test); notes/items/gh-stanfordnlp-dspy.md (merges separately optimized components, assuming they combine independently); notes/items/gh-tencent-skillhone.md (whole-bundle edits, fixed 0.02 gain, no test); notes/items/gh-tianyucodings-jevharness.md (whole-spec rewrites accepted on one minibatch win); notes/items/arxiv-org-abs-2610-36774.md; notes/items/gh-sentient-agi-evoskill.md (any-margin entry; large skill edits)
- +9 more like these, each the note's judgement and the case to avoid: notes/items/gh-proteus-evolve-proteus.md (ties accepted, no test or pairing); notes/items/gh-quqxui-rsi-flow.md (summed gain over a threshold, no test); notes/items/gh-simple-agent-lab-rsihub.md (non-decreasing gate on a small split, no test); notes/items/gh-stanfordnlp-dspy.md (merges separately optimized components, assuming they combine independently); notes/items/gh-tencent-skillhone.md (whole-bundle edits, fixed 0.02 gain, no test); notes/items/gh-tianyucodings-jevharness.md (whole-spec rewrites accepted on one minibatch win); notes/items/arxiv-org-abs-2610-36774.md; notes/items/gh-sentient-agi-evoskill.md (any-margin entry; large skill edits)

## History
- 2026-11-16 b21: created from RRSI; no idea held constraining a search's moves to keep out-of-distribution gains; hub self-improvement-stalls (noise reported as a gain)
- 2026-11-16 b21: cost-aware-admissibility, prune-set-for-removal, annealed-edit-budget (technique) and regularized-search-gains-in-and-out, unregularized-search-overfit-evolve-set (evidence+) attached at creation
- 2026-11-16 b21: adoptions-on-flat-test-scores (evidence+) attached from DSH harness evolution; statement unchanged
- 2026-11-16 b21: refined with Reef; statement unchanged
- 2026-11-16 b21: one-component-edit-gate (technique) attached from dsh-soul; statement unchanged
- 2026-11-16 b21: refined with the DGM repo; statement unchanged
- 2026-11-16 b22: refined with SkillOpt (two lines); statement unchanged
- 2026-11-16 f-b21: DGM line made a bound (verifier b21: the source argues for bounding what may be edited, against keeping the edit space open); statement unchanged
- 2026-11-16 b23: refined with Proteus; statement unchanged
- 2026-11-16 b23: refined with RSI-Flow; statement unchanged
- 2026-11-16 b23: refined with RSIHub; the Proteus, RSI-Flow and RSIHub lines (all b23) folded into one counted line for room, content kept; statement unchanged
- 2026-11-16 b23: paired-se-gate-on-validation (technique) and verified-edits-did-not-compose (evidence+) attached from cap-evolve; statement unchanged
- 2026-11-16 b23: refined with DSPy (counted line); statement unchanged
- 2026-11-16 b24: refined with SkillHone; statement unchanged
- 2026-11-16 b24: refined with JevHarness; statement unchanged
- 2026-11-16 b24: refuse-promotion-without-noise-estimate and one-hypothesis-then-yield (techniques) attached from hone; statement unchanged
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 2 lines counted; SkillHone and JevHarness moved into the count line
- 2026-11-16 b27: refined with the batched GEPA paper; statement unchanged
- 2026-11-16 b28: refined with the EvoSkill repo (counted line, the case to avoid: any-margin frontier entry and large single edits); one counted gloss shortened for room; statement unchanged
- 2026-11-16 b30: cost-breaks-ties-only (technique) attached from Context Language Models; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b31: rejection-blocks-repeat-without-new-evidence (technique) attached from backpass; statement unchanged
- 2026-11-16 b32: refined with the Meta-Harness repo (counted line); predicted-effect-per-proposal (technique) attached; statement unchanged
- 2026-11-16 b34: Implementations line from CLEO statement unchanged
