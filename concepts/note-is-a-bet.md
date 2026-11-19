---
name: A note is a bet on future usefulness
aliases: [outcome-based memory pruning, utility-scored memory]
kind: principle
parent: null
theme: agent-memory
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations: []
---
Each note is a prediction that it will be useful later. A few well-chosen notes beat many, and later outcomes settle the bet: retire notes whose use leads to bad results.

## Implementations
- Article: notes framed as predictions
- notes/items/arxiv-org-abs-2505-16067.md: memory-management study charges each task's outcome to the record it retrieved and deletes low scorers after n uses
- notes/items/arxiv-org-abs-2508-06433.md: Memp counts hits and successes per procedure and deletes any with 3+ hits under 50% success; more retrieved items help, plateau, then hurt
- notes/items/arxiv-org-abs-2605-12978.md: memory-collapse study: utility rises, peaks, then falls as lessons accumulate; pruning whole entries beat append-only (64.0 vs 50.0)
- notes/items/gh-coldteadotai-abide.md: Abide lists rules checked 20+ times that never fired, and switches off rules that never decide or fire on 60% of hunks
- notes/items/arxiv-org-abs-2608-14036.md: a skill should stay only if paired runs show it beats its absence; each adds its own misapplication mode (unmeasured)
- notes/items/arxiv-org-abs-2607-10113.md: survey patterns: focused skill libraries beat comprehensive ones, even subsets; prune and merge are load-bearing at moderate size, monotonic growth the common failure (graded B/C, second-hand)
- +8 more like these: notes/items/gh-kunchenguid-backpass.md (outcome unchecked; avoid); notes/items/gh-letta-ai-letta-code.md (avoid); notes/items/gh-nousresearch-hermes-agent.md; notes/items/dikrana-dev-blog-agent-memory-revisited.md (memory never swept; avoid); notes/items/dikrana-dev-blog-agent-memory-revisited.md (count accept and reject events, unmeasured); notes/items/gh-alexparamonov-pi-subagents-lite.md (unmeasured); notes/items/gh-qybaihe-mu.md (unfollowed lessons retire); notes/items/arxiv-org-abs-2610-07757.md (almost all observed practice; no outcome measured)
- notes/items/arxiv-org-abs-2608-03392.md: more retained experience is not necessarily better; pruning sometimes beats accumulation, and items with small or negative removal contribution go up for retirement (survey, second-hand)
- bound: notes/items/arxiv-org-abs-2610-11007.md: transcripts show compliance and harm of loaded rules but never their gain; deleting the most-ignored rule is blind to value; retire by measured gain (theory)
- notes/items/gh-mem0ai-mem0.md: "when in doubt, extract" suits recall benchmarks where a miss costs more than noise, not context an agent is shaped by (the case to avoid, inferred)
- notes/items/arxiv-org-abs-2305-16291.md: a rewritten skill keeps its name, old versions pile up on disk, and nothing removes bad skills (the case to avoid)
- notes/items/gh-sisyphuslabs-dori-superagent.md: each lesson carries an outcome mark (pending, helped, no-effect, harmful, encoded), set by hand (inferred); up to 8 newest pending or helped lessons go above the next brief
- notes/items/gh-google-research-reasoning-bank.md: the bank has no consolidation, deduplication, decay or pruning and only grows, so it drifts and duplicates (the case to avoid, unmeasured)
- notes/items/arxiv-org-abs-2611-04456.md: a skill edited often may be useful or broken; without task outcomes edit counts do not show value (unmeasured)
- notes/items/forum-cursor-com-t-are-my-memories-gone-144057.md: Cursor's rules docs advise adding a rule only after the agent makes the same mistake repeatedly (unmeasured)
- sources/repos/OpenHands__extensions.md: learning from review history drops bot and short comments, keeps only categories with 3 or more similar comments, and treats producing nothing as fine (unmeasured)
- sources/repos/QoderAI__better-harness.md: a learning-loop pattern counts as recurring only after two independent comparable task episodes with the same reviewed signature, each paired with a negative control (unmeasured)
- sources/repos/kunchenguid__backpass.md: the memory file and skills are edited from what recorded agent sessions show happened, one bounded, human-reviewed step per run, not from what a person remembers (unmeasured)
- sources/repos/openclaw__openclaw.md: a background review every 10 model iterations saves lessons as learned skills, and learned skills unused for 30 days are archived (unmeasured)
- sources/repos/yamadashy__repomix.md: a notebook skill gives each note a 30-day lifespan that resets when it is read or applied, an explicit used call counting more than a read; stale notes move to trash (unmeasured)

## History
- 2026-11-15 seed: created from the worked example in FRAMEWORK.md section 8
- 2026-11-15 b1: refined with the memory-management study; added "outcomes settle the bet", since it shows the bet can be scored and that retrieval frequency is a poor proxy
- 2026-11-15 b2: refined with Memp; statement unchanged; a second outcome-scored retirement rule, and its retrieval-count curve supports 'few beat many'
- 2026-11-15 b2: refined with the memory-collapse study; statement unchanged; pruning measured as a gain
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: gate-writes-by-expected-lifespan placed as child (PerMemBench)
- 2026-11-16 s2: hub review v2 applied (signed off): hub store-fills-with-the-wrong-things; relations to experience-copying dropped
- 2026-11-16 b5: refined with Abide; statement unchanged; rules as bets, retired when they never fire
- 2026-11-16 b11: refined with the agent-skills study; statement unchanged
- 2026-11-16 b12: futility-stop-count (technique) attached; statement unchanged
- 2026-11-16 b21: shadow-then-rollback (technique) attached from dsh-soul; statement unchanged
- 2026-11-16 b30: refined with the skill-library lifecycle survey (two survey patterns); statement unchanged
- 2026-11-16 b30: refined with the self-evolving coding agents survey; statement unchanged
- 2026-11-16 b30: bounded with the always-loaded context curation paper; explore-then-commit-edits (technique) attached; statement unchanged
- 2026-11-16 b30: fact-lifecycle-gate (technique) attached from TokenEconomizer; statement unchanged
- 2026-11-16 b30: few-memory-cards-did-most-harm (evidence+) attached from MemUse; statement unchanged
- 2026-11-16 b31: validated-use-renews-memory (technique) and cited-memory-raised-merge-rate (evidence+) attached from the Copilot Memory docs; statement unchanged
- 2026-11-16 b31: refined with backpass (counted line); harm-not-noncompliance-retires-rule (technique) attached; statement unchanged
- 2026-11-16 b31: refined with Letta Code (counted line); statement unchanged
- 2026-11-16 b31: refined with Hermes Agent (counted line: no eval of whether the learning loop improves outcomes, the case to avoid); statement unchanged
- 2026-11-16 b31: retire-unused-skills-by-age (technique) attached from Hermes Agent; statement unchanged
- 2026-11-16 b32: few-tests-ever-catch-breaks (evidence+) attached from the Google SWE book ch. 23; statement unchanged
- 2026-11-16 b35: refined with Agent Memory, Revisited (two counted lines); auto-memory-mostly-had-better-homes and bot-skill-edits-mostly-rejected (evidence+) attached; the survey line moved into the count for room, content kept; statement unchanged
- 2026-11-16 b36: refined with pi-subagents-lite (counted line); one older gloss shortened for room, wording only; statement unchanged
- 2026-11-16 b36: correction-pressure (technique) attached from the AGENTS.md curator issue; statement unchanged
- 2026-11-16 b38: refined with mu (counted line); statement unchanged
- 2026-11-16 f-b33: refined with RepoNorm (counted line), replacing the dropped finding norm-package-mostly-observed-practice (verifier b33, log 4471: a composition count measures no outcome); 2608-03392, Abide, Memp, 2608-14036 and 2610-11007 lines reworded shorter for room, content kept; statement unchanged
- 2026-11-16 m-b35: trimmed after merging parallel lanes
- 2026-11-16 b40: refined with the mem0 repo (overflow line); statement unchanged
- 2026-11-16 f-fix-b35: 2608-14036 line gets back 'should stay', the note's proposal, not a description (verifier fix-b35, log 5352); the other four lines f-b33 reworded cannot be restored from the files at hand
- 2026-11-16 f-m-b35: the second lane copy of the 2610-11007 bound line removed, kept once (verifier m-b35, log 5384); 2607-10113 'graded B/C' and 2608-03392 'second-hand' hedges confirmed present (verifiers b36 log 4874, b38 log 5240); statement unchanged
- 2026-11-16 b49: Implementations line from Voyager; statement unchanged
- 2026-11-16 b52: evidence attached from Skill Dreaming; statement unchanged
- 2026-11-16 f-b47: refined with dori-superagent (verifier b47, log 6995: the b47 line was logged but never written); statement unchanged
- 2026-11-16 f-fix-b51: the note's hedge restored on the dori line, 'set by hand (inferred)' (verifier fix-b51, log 8192); statement unchanged
- 2026-11-16 b60: refined with the ReasoningBank repo study; statement unchanged
- 2026-11-16 b64: refined with the skill-evolution mining study; skill-keep-or-cut-by-reads-and-edits (technique) attached; statement unchanged
- 2026-11-16 b64: refined with the Cursor Memories thread; statement unchanged
- 2026-11-17 b95: capped-skeptical-lessons (technique) attached from the dsh-harness-evolution repo study; statement unchanged
- 2026-11-17 b95: prune-bullets-by-harm-margin (technique) attached from the Reef repo study; statement unchanged
- 2026-11-17 b101: refined with the OpenHands learn-from-code-review skill; statement unchanged
- 2026-11-17 b103: refined with the better-harness repo study; statement unchanged
- 2026-11-17 b132: generated-memory-gain-peaked-then-fell (evidence+) attached from the DAEDALUS repository; statement unchanged
- 2026-11-18 b136: refined with the backpass repo study; statement unchanged
- 2026-11-18 f-b134: counters-inform-removal-not-trigger dropped as a rival of bullet-use-counters, from the same repository (verifier b134, log 18455); statement unchanged
- 2026-11-18 b141: consolidating-appendix-recovered (evidence+) attached from the SkillOpt repo study; statement unchanged
- 2026-11-18 b147: refined with the OpenClaw repo study; statement unchanged
- 2026-11-18 b151: Implementations line from the mu repo study; statement unchanged
- 2026-11-18 b155: credit-insight-on-verified-fix (technique) attached from the RSIHub repo study; statement unchanged
- 2026-11-18 f-b151: verifier b151 (log 20167): the counted line already lists 'notes/items/gh-qybaihe-mu.md (unfollowed lessons retire)'; a second study of one repository is not a second source; qybaihe__mu line removed; statement unchanged
- 2026-11-18 b164: refined with the Repomix repo study; statement unchanged
- 2026-11-18 b165: Implementations line from the agent_memory_manage repo study (dead-memory sweep, not on the paper-note line); statement unchanged
- 2026-11-18 f-b165: agent_memory_manage repo line removed (verifier b165, log 21793): its dead-memory sweep is the paper's periodical deletion, which the paper note already covers and finds a poor proxy, and a frequency sweep is not outcome-settled retirement; statement unchanged
- 2026-11-18 f-b136: kunchenguid__backpass line removed (verifier b136, log 18707): the same repository is already counted on this idea, as the case to avoid
- 2026-11-18 c: obeyed-ban-hides-its-refutation demoted to technique obeyed-ban-hides-its-refutation, attached here ("Applied to a learned rule that forbids an action": it bounds how note-is-a-bet's "later outcomes settle the bet" works ("silence after deployment is not confirmation") rather than deciding a separate choice.)
- 2026-11-18 f-assess: playbook-beat-prompt-optimizer and pruning-trailed-unpruned-memory (evidence-) attached (assessment item 6): accumulated or unpruned memory beat concise or pruned memory; statement unchanged, rewording proposed
