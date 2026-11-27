---
name: "Regulating how a harness search moves can limit overfitting"
aliases: [regularized self-improvement, RRSI]
kind: pattern
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: optimizer-prompts-omit-measurement, type: overlaps, why: "shared: both shape how a harness search edits; differs: that one sets what the editor is told, this one edit count, noise and cost"}
  - {to: many-comparisons-inflate-the-best, type: overlaps, why: "shared: accepting gains inside noise promotes chance wins; differs: this constrains each step of the search (edit count, cost, removal), not only the final pick"}
  - {to: holdout-matches-the-claim, type: supports, why: "the overfitting it guards against shows most clearly on data the search did not select on"}
---
A harness search can climb its evolve set while out-of-distribution gains shrink. Regulating how it moves can help, such as limiting edits, treating gains within run-to-run noise as unestablished and not adding cost without benefit.

## Implementations
- notes/items/gh-google-research-rrsi.md: RRSI drafts two candidates per round in git worktrees, screens them, scores both on the full evolve set and fast-forwards to an admissible winner; the incumbent is always a commit
- notes/items/gh-human-agent-society-reef.md: a publish rule of wins minus losses above a margin has no error control and will promote noise on small task sets (unmeasured; the case to avoid)
- bound: notes/items/gh-jennyzzt-dgm.md: letting the agent rewrite its whole harness drives both cost and objective hacking; a bounded edit space keeps runs comparable and cheap (unmeasured)
- notes/items/gh-microsoft-skillopt.md: a cap on edits per step (default 4, decaying to 2) works like a learning rate; surplus edits are ranked and the top ones kept (unmeasured)
- notes/items/arxiv-org-abs-2611-03434.md: CLEO changes one thing per candidate and keeps it only past a margin and a no-added-cost review
- +10 more like these, each the note's judgement and the case to avoid: notes/items/gh-stanford-iris-lab-meta-harness.md; notes/items/gh-proteus-evolve-proteus.md (ties accepted, no test, unpaired); notes/items/gh-quqxui-rsi-flow.md (summed gain over threshold, no test); notes/items/gh-simple-agent-lab-rsihub.md (non-decreasing gate, small split, no test); notes/items/gh-stanfordnlp-dspy.md (assumes separately optimized components combine); notes/items/gh-tencent-skillhone.md (whole-bundle edits, fixed 0.02 gain, no test); notes/items/gh-tianyucodings-jevharness.md (whole-spec rewrite kept on one minibatch win); notes/items/arxiv-org-abs-2610-36774.md; notes/items/gh-sentient-agi-evoskill.md (any-margin entry; large skill edits); notes/items/gh-microsoft-skillopt.md (any strictly higher mean on a small split, no test)
- notes/items/gh-caoshiyi-eat.md: one free structural search produced 42 distinct roles over 73 iterations, with no per-change attribution (the case to avoid; attribution loss inferred)
- notes/items/gh-langchain-ai-deepagents.md: better-harness keeps a change if train plus holdout passes strictly rise, with the holdout hidden from the proposer; on small splits this accepts noise (the case to avoid, inferred)
- notes/items/gh-anative-lab-evoagentx.md: EvoAgentX's SEW and AFlow let a model rewrite whole workflows, changing many elements at once, so the note says a gain cannot be traced to one (the case to avoid, unmeasured)
- notes/items/gh-moonriver0922-dsai6707-pace.md: PACE drops a prompt only if a no-costlier one shares 8+ scored samples with it and beats it on a paired bootstrap lower bound; other pairs stay undecided; held-out gain not significant
- notes/items/arxiv-org-abs-2511-12884.md: since context files grow by accretion, give the search a mutation operator that deletes a section beside additions (unmeasured)
- notes/items/arxiv-org-abs-2604-19821.md: JTPRO merges each draft into the best instructions with a model that never deletes a rule unless contradicted, a growing playbook (the case to avoid; unmeasured)
- sources/repos/Infini-AI-Lab__hermit.md: Hermit's Harness² splits editing into a session for how the agent works and one for what a practitioner knows (unmeasured)
- sources/repos/MSR-Orchard__Self-HPO.md: Self-HPO promotes a harness candidate only at +1.0 over the best kept one, with more tasks gained than lost and its mechanism acting at least once; a McNemar p is recorded (unmeasured)

- sources/repos/Human-Agent-Society__reef.md: the compare policy scores candidate and head on the same (task, repeat) pairs and publishes when wins minus losses, or the mean gap, exceed a set margin; floor and none are weaker gates (unmeasured)
- sources/repos/QoderAI__better-harness.md: its research basis reports that every published self-improvement result that reliably improves adds an acceptance gate, and loosely controlled self-revision is the failure mode (unmeasured)

- sources/repos/THU-Agent__continual-harness-evolution.md: a proposer skill demands one mechanism per candidate, no task names, and rules useful to a human on many unfamiliar tasks (unmeasured)
- sources/repos/THU-Agent__continual-harness-evolution.md: a memory-system proposer is told parameter sweeps almost always regress or tie, and a candidate differing from its base only in constants must be rewritten with a new mechanism (unmeasured)
- sources/repos/garrytan__g-harness-evals.md: loop rules: keep a change only past a measured noise floor, count breaks apart from fixes, re-confirm the top three on fresh tasks, give the proposer one bit from held-out data (unmeasured)
- sources/repos/gepa-ai__gepa.md: against drift such as copied training keywords or a changed rating scale, the FAQ adds anti-overfit and task-preservation constraints to feedback or asks for the smallest targeted edit (unmeasured)
- sources/repos/langchain-ai__deepagents.md: better-harness keeps a harness edit only if combined train plus holdout passes rise, so the holdout also drives selection and is not a clean held-out set (the case to avoid, unmeasured)
- sources/repos/microsoft__AutoSaddler.md: a child harness is accepted when its mean over matched cases on the same training batch is strictly above the parent's, with no margin for run-to-run noise (the case to avoid, inferred)
- sources/repos/microsoft__SkillOpt.md: the authors say cosine edit-budget schedules beat constant ones, 4-16 edits per step beat extremes and skills converge in 2-4 epochs, with no data shown (unmeasured)
- bound: sources/repos/microsoft__AutoSaddler.md: a phased schedule lets the first rounds (25 in the full config) change code and tools, then a verifier rejects any code change, narrowing what later rounds may edit (unmeasured)
- sources/repos/microsoft__SkillOpt.md: one mode leaves the per-step edit count to the optimizer, with no default budget, clamped only to the edits available, an unregulated design (unmeasured)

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
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 b53: refined with EAT; statement unchanged
- 2026-11-16 b60: refined with Deep Agents; statement unchanged
- 2026-11-16 b67: refined with EvoAgentX; statement unchanged
- 2026-11-17 b68: refined with PACE; statement unchanged
- 2026-11-17 b70: refined with Agent READMEs; statement unchanged
- 2026-11-17 b70: refined with JTPRO; statement unchanged
- 2026-11-17 b90: reflection-inflates-prompts and plateau-gate-off-collapsed (evidence+), reflection-cap-hurt (evidence-) attached; statement unchanged, no rewording proposed since the cap result sits inside the repo's own seed noise
- 2026-11-17 b95: next-batch-and-family-guards (technique) attached from the dsh-harness-evolution repo study; statement unchanged
- 2026-11-17 b95: target-repairs-no-test-gain (evidence+) attached from the dsh-harness-evolution repo study; statement unchanged
- 2026-11-17 b95: refined, Implementations line from the Reef repo study
- 2026-11-17 b96: refined with the Hermit repo; statement unchanged
- 2026-11-17 b98: refined with the Self-HPO repo study; statement unchanged
- 2026-11-17 f-b96: measurement-words clause of the Hermit line moved to the new idea optimizer-prompts-omit-measurement, with an overlaps relation (verifier b96, log 14058); the INV/DOM split stays here; statement unchanged
- 2026-11-17 f-b98: Self-HPO line limited to what the repo note says (verifier b98, log 14259): 'one run per candidate, margin not checked against noise' came from the paper note, not this source; statement unchanged
- 2026-11-17 b103: refined with the better-harness repo study; statement unchanged
- 2026-11-17 b106: refined with the continual-harness-evolution repo; statement unchanged
- 2026-11-17 f-b106: refined with the continual-harness-evolution constants-only rule, moved from search-from-an-archive (verifier b106, log 15123); statement unchanged
- 2026-11-17 b126: refined; Implementations line from the agent-eval-harness repo study
- 2026-11-17 b126: refined; second Implementations line from the g-harness-evals repo study
- 2026-11-17 b127: refined; Implementations line from the GEPA repo study; statement unchanged
- 2026-11-17 b127: proposer-new-mechanisms-no-delegation (technique) attached from the GEPA repo study; statement unchanged
- 2026-11-17 f-b126: agent-eval-harness line removed (verifier b126, log 17421): its optimizer is cap-evolve, whose gate is already the technique paired-se-gate-on-validation here; stored as a Sources line there; statement unchanged
- 2026-11-18 b137: refined with the deepagents repo study; statement unchanged
- 2026-11-18 b140: Implementations line and capability-then-steering-phases (technique) from the AutoSaddler repo study; statement unchanged
- 2026-11-18 b141: refined with the SkillOpt repo study; no-gate-nightly-collapse (evidence+), accept-every-edit-beat-gate-strong-model (evidence-) and optimizer-chooses-edit-count (technique) attached; signed-off statement unchanged
- 2026-11-18 f-b140: verifier b140 (log 19165): bound: line from the AutoSaddler repo study, replacing the dropped technique capability-then-steering-phases; statement unchanged
- 2026-11-18 f-b141: verifier b141 (log 19208): Implementations line from the SkillOpt repo study, replacing the dropped technique optimizer-chooses-edit-count; statement unchanged
- 2026-11-18 b155: reject-near-duplicate-diffs (technique) attached from the RSIHub repo study; statement unchanged
- 2026-11-18 b156: gated-optimizer-sealed-test-gains and optimizer-without-tool-guidance-edited-only-prompt (evidence+), minimum-edit-size-rule, graded-plateau-signal-with-noise-bar and bayesian-accept-with-canary-tasks (techniques) attached from the cap-evolve repo study; statement unchanged
- 2026-11-18 f-b137: langchain-ai__deepagents line removed (verifier b137, log 18747): the same better-harness example from the deepagents note is already on this idea as the case to avoid
- 2026-11-27 improving-the-harness closeout: relation why (to holdout-matches-the-claim) revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
- 2026-11-27 p: owner accepted proposal regularize-search-moves@improving-the-harness-walkthrough-2026-11-27; statement replaced
- 2026-11-27 improving-the-harness closeout: display name revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
