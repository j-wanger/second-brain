---
name: Distill reusable lessons from successful runs
aliases: [workflow induction, skill extraction, curated cheatsheet, test-time learning]
kind: process
parent: capture-now-organize-later
theme: agent-memory
io: {input: logged runs graded successful, operation: "dedupe and abstract into short routines, verified tools or edge cases; rewrite the file each time", output: small lessons file given to the agent on later tasks}
hubs:
  - {hub: repeated-mistakes, role: primary}
  - {hub: store-fills-with-the-wrong-things, role: also}
relations:
  - {to: freeze-memory-before-scoring, type: supports, why: learned lessons must not be learned on scored items}
  - {to: lesson-states-the-class-not-the-case, type: overlaps, why: "shared: a lesson is written in general form, not as the concrete case; differs: that one starts from a correction and warns against an exception list"}
  - {to: search-memory-as-tested-factors, type: overlaps, why: "shared: past runs become reusable lessons; differs: there lessons may be summaries, hypotheses or factors, with any claimed effect supported by appropriate evidence"}
  - {to: select-changes-with-the-deployed-agent, type: overlaps, why: "shared: organized lessons are checked before use; differs: there a change is checked on the configuration that will run it, replaying tasks being one way where valid"}
---
Organize successful runs into a few reusable lessons (routines with placeholders, or a verified tool) for later tasks. Test them against the raw runs they came from; raw sometimes wins.

## Implementations
- notes/items/arxiv-org-abs-2409-07429.md: AWM induces per-site workflow files from judged-successful trajectories, by LM prompt or by rule-based dedupe
- notes/items/arxiv-org-abs-2508-06433.md: Memp builds procedures (scripts, trajectories or both) from past runs, retrieved by task similarity; GPT-4o-built memory lifted Qwen2.5-14B
- bound: notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning distills failed runs too (labelled FAIL); gains held, failure insights not isolated
- bound: notes/items/arxiv-org-abs-2605-12978.md: memory collapse: lessons from perfect input decayed under streamed updates; mixed families sped it
- bound: notes/items/arxiv-org-abs-2606-04329.md: MPBench: experience-to-procedure is a write channel; a planted step in a trace becomes a reusable skill with no validation
- bound: notes/items/arxiv-org-abs-2608-08311.md: Ouroboros pattern register turns recurring failures into error class, root cause and structural fix; its CL-Bench result shows stale lessons and wrong-domain retrieval
- notes/items/anthropic-com-engineering-equipping-agents-for-the-real-world-with-agent-skills.md: the model writes its own successes and mistakes back into the skill; inside scored runs this leaks evaluation results into context (unmeasured)
- +7 more like these: notes/items/gh-rtk-ai-rtk.md (fail-then-succeed command pairs mined into rules, unmeasured); notes/items/arxiv-org-abs-2509-19349.md (periodic summaries of results become prompt recommendations, unmeasured); notes/items/gh-sentient-agi-evoskill.md (skill folders, not a tuned prompt); notes/items/arxiv-org-abs-2607-10113.md (curated or verified skills beat unverified self-generated ones; write-time abstraction beats read-time summarization; graded survey patterns, second-hand); notes/items/gh-anthropics-skills.md (repeated helper bundled); notes/items/arxiv-org-abs-2504-07952.md (cheatsheet rewritten after each query); notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md (recipes with failed attempts, unmeasured)
- notes/items/arxiv-org-abs-2305-16291.md: verified task code becomes a growing skill library, so a black-box model improves without fine-tuning
- +8 more like these: notes/items/gh-rtk-ai-rtk.md (fail-then-succeed command pairs mined into rules, unmeasured); notes/items/arxiv-org-abs-2509-19349.md (periodic summaries of results become prompt recommendations, unmeasured); notes/items/gh-sentient-agi-evoskill.md (skill folders, not a tuned prompt); notes/items/arxiv-org-abs-2607-10113.md (curated or verified skills beat unverified self-generated ones; write-time abstraction beats read-time summarization; graded survey patterns, second-hand); notes/items/gh-anthropics-skills.md (repeated helper bundled); notes/items/arxiv-org-abs-2504-07952.md (cheatsheet rewritten after each query); notes/items/codescene-com-blog-case-study-refactoring-at-scale-with-agents.md (recipes with failed attempts, unmeasured); notes/items/arxiv-org-abs-2509-25140.md (ReasoningBank (short lessons from judged successes and failures))
- notes/items/gh-google-research-reasoning-bank.md: the repo distils at most 3 strategy items per judged run, from successes and failures alike, and injects the nearest past task's items at start
- notes/items/gh-deepsoftwareanalytics-swe-factory.md: SWE-Factory gives a new task the closest-version successful setup from the same repo as a reference Dockerfile and eval script, picking randomly among ties (unmeasured as a context element)
- notes/items/anthropic-com-research-code-execution-with-mcp.md: working code from a run is saved as a function, and adding a SKILL.md turns it into a reusable skill (unmeasured)
- sources/repos/DeepSoftwareAnalytics__swe-factory.md: successful environment setups go to a shared pool; a new task gets the same repository's exact or closest earlier-version Dockerfile as an optional reference (unmeasured)
- sources/repos/GAIR-NLP__OpenSWE.md: OpenSWE offers the writer agent a working Dockerfile from the closest earlier version of the same repo as an optional reference (unmeasured)
- sources/repos/Infini-AI-Lab__hermit.md: Hermit counts repairs on each learned tool and on the third deletes it, with every briefing line routing to it, and puts its content back into prose (unmeasured)
- sources/repos/NJU-LINK__CodeTracer.md: for an unknown log format a model writes a parser and skill file, the parser is run in a subprocess with errors fed back up to 3 times, and the passing skill is cached for reuse (unmeasured)
- sources/repos/QoderAI__better-harness.md: distils skills from session paths that recur across similar tasks and are backed by final output and verification, not from the most frequent calls, which are often rereads or retries (unmeasured)
- sources/repos/anthropics__skills.md: when every test run of a skill has the agent write the same helper script, the script is bundled into the skill and the skill told to use it (unmeasured)
- sources/repos/parcadei__Continuous-Claude-v3.md: a skill tallies patterns across session learnings and recommends a skill, hook or rule at 3+ sessions (step sequences become skills, event checks hooks); shipped rules cite their source sessions (unmeasured)
- bound: sources/repos/stanfordnlp__dspy.md: a demo set learned on a small trainset describes that trainset and may not help unlike inputs, while an instruction rewrite tends to transfer (stated as a default, unmeasured)
- sources/repos/suzgunmirac__dynamic-cheatsheet.md: repo study: a black-box model curates a concise cheatsheet of transferable strategies and code snippets across queries, rather than whole transcripts, with no weight updates (unmeasured here)

## History
- 2026-11-15 b1: created from AWM, partial overlap with capture-now-organize-later
- 2026-11-15 b1: refined with Dynamic Cheatsheet; widened from routines to lessons incl. verified tools, added that curated beats raw history (DC full-history arm fell below baseline)
- 2026-11-15 b2: refined with Memp; statement unchanged; the writer model matters more than the user model
- 2026-11-15 b2: bounded with Memory Transfer Learning ("only successes" may be too strict); corrected with memory collapse: "raw history does not help" was too strong, now "test against raw"
- 2026-11-15 s1: overlaps with capture-now-organize-later turned into parent; statement cut to what it adds; project content moved to consumption layer
- 2026-11-15 b3: bounded with MPBench; statement unchanged; skill creation needs the same write checks as memory
- 2026-11-15 b3: bounded with Ouroboros; statement unchanged; lessons from failures again, and lessons going stale
- 2026-11-16 s2: hub review v2 applied (signed off): hub repeated-mistakes, also store-fills-with-the-wrong-things; relations to abstract-over-concrete-memory dropped
- 2026-11-16 b9: own-prior-tests-raise-retry (evidence+) attached from Req2Test-Bench; statement unchanged
- 2026-11-16 b10: refined with Anthropic's Agent Skills post; statement unchanged
- 2026-11-16 b11: distilled-skill-beats-cleaned-traces, skills-fix-execution-not-logic, plan-below-none-skill-above attached (agent-skills study); statement unchanged
- 2026-11-16 b14: refined with rtk (counted line); statement unchanged
- 2026-11-16 b16: refined with ShinkaEvolve; statement unchanged
- 2026-11-16 b18: distilled-record-gain-within-noise (evidence+) and four-field-experience-record (technique) attached from VibeMemBench; statement unchanged
- 2026-11-16 b19: overlaps relation to search-memory-as-tested-factors added (ExpEvolve); statement unchanged
- 2026-11-16 b28: refined with the EvoSkill repo (counted line); statement unchanged
- 2026-11-16 b30: refined with the skill-library lifecycle survey (counted line, two survey patterns); statement unchanged
- 2026-11-16 b30: refuse-incomplete-lessons (technique) and harness-library-ablation (evidence+) attached from Harness^2; statement unchanged
- 2026-11-16 f-b26: evolved-skills-raised-qa-scores (evidence+) attached from EvoSkill, moved from search-from-an-archive (verifier b26, log 3295); statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 b31: refined with anthropics/skills (counted line); statement unchanged
- 2026-11-16 b31: broad-rule-needs-cross-domain-instances (technique) and learned-rules-claimed-pass4-gain (evidence+) attached from the Agentic Context Engine repo; statement unchanged
- 2026-11-16 b32: refined with Letta's skill-learning post (counted bound); trajectory-skills-raised-score (evidence+) and reflect-then-write-skill-file (technique) attached; statement unchanged
- 2026-11-16 b32: mined-rule-taxonomy-raised-precision (evidence+) attached from BitsAI-CR; statement unchanged
- 2026-11-16 b34: Implementations line from the CodeScene refactoring case (counted in the overflow); statement unchanged
- 2026-11-16 m-b31: trimmed after merging parallel lanes
- 2026-11-16 f-b32: 2607-10113 counted-entry gloss gets back 'curated or' and 'write-time abstraction beats read-time summarization' (verifier b32, log 4207: the b32 refine dropped another source's separate claim for room); statement unchanged
- 2026-11-16 f-b32: verifier-logs-raised-skill-gain attached as evidence- (verifier b32, log 4206: failure-informed skills beat success-pattern skills by 6.7 points); the Letta bound line it duplicated removed; statement unchanged
- 2026-11-16 b40: distilled-lessons-below-no-memory (evidence-) and experiential-memory-beat-raw-on-tau2 (evidence+) attached from Memory Tax; statement unchanged
- 2026-11-16 b49: Implementations line and verified-code-skill-library from Voyager; statement unchanged
- 2026-11-16 b50: refined with ReasoningBank (counted line); failure-lessons-mixed (evidence-) and short-titled-lesson-items (technique) attached; statement unchanged
- 2026-11-16 b52: evidence attached from the cost-inefficient behaviours paper; statement unchanged
- 2026-11-16 b52: evidence attached from Skill Dreaming; statement unchanged
- 2026-11-16 b56: refined with GSE; bank-level-skill-evolution-raised-f1 attached; statement unchanged
- 2026-11-16 b60: refined with the ReasoningBank repo study; self-contrast-lesson-extraction attached; statement unchanged
- 2026-11-16 f-b56: GSE line removed (verifier b56, log 8545): GSE skills come from diagnosed failures, not successful runs; moved to reflect-only-on-fixable-failures; statement unchanged
- 2026-11-16 f-b60: self-contrast-lesson-extraction detached and dropped (verifier b60, log 9211): it was a rival of contrastive-pair-reflection; statement unchanged
- 2026-11-16 f-b62: overlaps relation to lesson-states-the-class-not-the-case (verifier b62, log 9530); statement unchanged
- 2026-11-16 b68: refined with SWE-Factory; statement unchanged
- 2026-11-17 b72: de-identified-fix-card (technique) attached from MemGovern; statement unchanged
- 2026-11-17 b80: refined with the code-execution-with-MCP post; statement unchanged
- 2026-11-17 b91: Implementations line from the SWE-Factory repository
- 2026-11-17 b94: refined with the OpenSWE repo note; statement unchanged
- 2026-11-17 b96: refined with the Hermit repo; statement unchanged
- 2026-11-17 b99: refined with the CodeTracer repo study; statement unchanged
- 2026-11-17 f-b96: learner-built-tool-hurt-acting-agent changed from evidence+ to evidence- (verifier b96, log 14033); the statement does not assert tools beat prose, so no rewording proposed
- 2026-11-17 b103: refined with the better-harness repo study; statement unchanged
- 2026-11-17 b110: promote-lesson-seen-in-two-projects (technique) attached from the ECC repo study; statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-18 f-b141: overlaps relation to gate-consolidation-on-replayed-tasks added (verifier b141, log 19197); statement unchanged
- 2026-11-18 b148: Implementations line from the Continuous-Claude-v3 repo study; statement unchanged
- 2026-11-18 b157: bound line from the DSPy repo study; statement unchanged
- 2026-11-18 b158: Dynamic Cheatsheet repo-study line added; statement unchanged
- 2026-11-18 c: learn-the-fix-not-the-failure demoted to technique learn-the-fix-not-the-failure, attached here (Mining "a failed action followed by the action that fixed it" and writing it "into the agent's instruction file" is a specific way to carry out induce-routines-from-successes's "organize successful runs into a few reusable lessons ... for later tasks".)
- 2026-11-27 improving-the-harness closeout: relation why (to search-memory-as-tested-factors) revised per improving-the-harness/3 (sources/owner/2026-11-27-walkthrough-improving-the-harness-3-search-and-learning.md; review/improving-the-harness-3-metadata-2026-11-27.json); relation why (to select-changes-with-the-deployed-agent) revised per improving-the-harness/5 (sources/owner/2026-11-27-walkthrough-improving-the-harness-5-acceptance.md; review/improving-the-harness-5-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
