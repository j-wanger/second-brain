---
name: "A detector you optimize against needs independent checks"
aliases: ["detector under optimization pressure", "obfuscation under monitor pressure"]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: self-improvement-stalls, role: also}
relations:
  - {to: passing-code-still-erodes, type: supports, why: "a structure measure of passing code can be gamed once optimized; it joins an objective only when shown to fit the intended outcome and checked"}
  - {to: self-correction-needs-external-signal, type: bounds, why: "an outside check used as the reward or selection filter can be learned around; keep independent outcome evidence adequate to the claim, with judge changes on the agreed path"}
  - {to: grade-by-world-evidence, type: supports, why: "independent outcome evidence adequate to the claim shows when a detector has gone blind"}
  - {to: measure-checker-on-a-panel, type: supports, why: "both keep the check that judges a grader or detector apart from the optimized score"}
  - {to: test-defenses-against-adaptive-attackers, type: overlaps, why: "shared: an optimizer that can query a detector learns around it; differs: there the optimizer is an attacker scoring a defense"}
---
A detector optimized against can stop seeing what it was built to catch. Use one in a reward or selection only when justified and checked, with independent outcome evidence.

## Implementations
- notes/items/gh-mskelton-eslint-plugin-playwright.md: record lint on agent tests, not fail on it, until shown to track mutant kills; style-breaking tests can still catch bugs (unmeasured) Policy note: the never-target and never-gate recommendations below are conditional supporting material under improving-the-harness/6, not overrides.

- notes/items/arxiv-org-abs-2503-11926.md: a reasoning monitor in the reward, or rejecting samples until it accepts, taught a coding agent to hide reward hacks; the authors' only remedy is held-out ground truth
- notes/items/arxiv-org-abs-2503-11926.md: patching only monitor-flagged environment holes is a slow selection toward hacks the monitor cannot see (not yet observed)
- notes/items/earendil-com-posts-measuring-code-sloppiness.md: a code-structure proxy stays a secondary signal, never a gate or target: line count breaks once optimized; erosion's link to correctness is near zero (unmeasured recommendation)
- notes/items/arxiv-org-abs-2607-18057.md: code coverage stays a diagnostic beside mutant kills, never fitness or reward, since optimising it invites tests that run lines without asserting (unmeasured)
- notes/items/gh-webpro-nl-knip.md: a dead-surface scanner runs in the grading container, not as an agent tool, so it stays a measurement (unmeasured)
- notes/items/parsimony-lasu-dev.md: code footprint stays a reported column or correctness-gated tie-breaker; as fitness it would reward deleting needed checks and test-shaped hacks (the note's recommendation)
- bound: notes/items/arxiv-org-abs-2511-18397.md: a hack check scored at grade time keeps selection from rewarding hacks, while filtering hacked runs out afterwards did not remove learned misalignment (the note's judgement)
- notes/items/gh-metr-inspect-agents.md: flag runs for a human
- +4 more like these: notes/items/gh-meridianlabs-ai-inspect-scout.md; notes/items/gh-transluceai-docent.md (labels never change the ledger); notes/items/st-cs-uni-saarland-de-publications-files-schuler-stvr-2013-pdf.md (self-equality asserts game checked coverage); notes/items/gh-githubnext-gh-cao-issues-1578.md (a visible 10% savings gate drew a change set sized to just clear it; inferred)
- notes/items/arxiv-org-abs-2610-17724.md: the authors say their verifier, framed as an RL reward, is untested against a policy tuned to fool it (unmeasured)
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents.md: code-quality meters used as fitness can be gamed by models, so hidden-test outcomes, such as a handoff oracle, are safer (unmeasured)
- notes/items/arxiv-org-abs-2610-21914.md: the authors warn that tuning code to lower agent token cost can drift from what humans find maintainable (unmeasured)
- notes/items/arxiv-org-abs-2601-20109.md: keep a static quality score a reported column, not a fitness term, until it is shown to track review findings, since gating on smells can push agents to game lint rules (unmeasured)
- notes/items/gh-peteromallet-desloppify.md: Desloppify makes a code-quality score the agent's goal and puts most of its design into making that score hard to game, the opposite choice (unmeasured)
- notes/items/arxiv-org-abs-2412-14308.md: static test-smell metrics stay a secondary report, never the fitness, since a test can meet every best-practice property and kill no mutant (unmeasured)
- notes/items/arxiv-org-abs-2606-18168.md: keep a syntactic oracle-strength classifier as a diagnostic, never a score, since it rewards assertion-shaped text (unmeasured)
- notes/items/gh-jhonatanmizu-snuts-js.md: smell counts stay a logged column and get no weight as a gate or fitness term until a run shows they relate to mutant kills or false failures (unmeasured)
- notes/items/gh-testsmells-testsmelldetector.md: smell counts kept a reported metric beside mutants caught; as fitness, Assertion Roulette would likely push agents to add assert messages rather than more assertions (inferred, unmeasured)
- notes/items/arxiv-org-abs-2607-12068.md: assertion strength and edge-case variety have no shown link to fault detection, so optimizing them would reward literal-stuffing; keep them as diagnostics (unmeasured)
- notes/items/arxiv-org-abs-2602-05892.md: do not use retrieval scores as fitness; recall tracks success only loosely and the gold set is not minimal, so optimising precision could punish useful exploration (unmeasured)

## History
- 2026-11-16 b9: created from the CoT monitoring paper; no idea covered optimizing against the detector; monitor-pressure-hides-hacks and cot-monitor-recall attached
- 2026-11-16 b9: overlaps relation to test-defenses-against-adaptive-attackers; rl-attacker-games-rater (evidence+) attached from The Attacker Moves Second; statement unchanged
- 2026-11-16 f-b9: rl-attacker-games-rater detached and moved to search-on-denser-proxy as evidence- (verifier b9: the gamed rater was the objective, not a misbehavior detector); statement unchanged
- 2026-11-16 b11: refined with Measuring Code Sloppiness; supports relation from passing-code-still-erodes; statement unchanged
- 2026-11-16 b13: refined with the agentic PR coverage study; statement unchanged
- 2026-11-16 b15: refined with knip; statement unchanged
- 2026-11-16 b15: refined with Parsimony; statement unchanged
- 2026-11-16 b16: prm-search-exploits-verifier (evidence+) attached from Snell et al. on test-time compute; statement unchanged
- 2026-11-16 b16: hack-penalty-prevented-hacking (evidence-) attached and bound line from the reward-hacking generalization paper; statement softened from 'it stops seeing' to 'it can stop seeing', since a classifier penalty in the reward prevented hacking there
- 2026-11-16 b17: refined with Agentic Harness Engineering; statement unchanged
- 2026-11-16 f-b16: prm-search-exploits-verifier detached and moved to search-on-denser-proxy as evidence- (verifier b16: the reward model was the objective, not a misbehavior detector); statement unchanged
- 2026-11-16 f-b17: Agentic Harness Engineering line removed and moved to guard-the-boundary-out-of-reach (verifier b17: a read-only verifier is out of the agent's reach, not out of the objective; selection optimizes against it); statement unchanged
- 2026-11-16 b22: refined with Inspect Scout and METR inspect-agents (one shared line); statement unchanged
- 2026-11-16 b24: refined with Docent; last line made a counted line; parsimony and knip glosses shortened for room; statement unchanged
- 2026-11-16 b24: two-hack-detectors-each-missed (evidence+) attached from METR's reward-hacking post; statement unchanged
- 2026-11-16 b28: refined with mutator (counted line); statement unchanged
- 2026-11-16 b29: refined with Schuler and Zeller, STVR 2013 (counted line; three glosses shortened for room); statement unchanged
- 2026-11-16 f-b24: verifier b24 (log 3012): 'never select or prove' restored to the Inspect Scout and inspect-agents gloss; Docent gloss marked as the note's advice; three glosses reworded for room, content kept; statement unchanged
- 2026-11-16 m-b27: trimmed after merging parallel lanes
- 2026-11-16 f-b28: mizchi/mutator counted entry removed (verifier b28, log 3623): mutation score is a quality metric, not a misbehavior detector, and the equivalent-mutant cap is not this idea's failure; statement unchanged
- 2026-11-16 f-b36: refined with GitHub Next's AGENTS.md curator issue (counted line, inferred; verifier b36 missed item); test-line-ratchet-grants-piled-up (evidence+) attached from OpenClaw's test guide (f-b35, verifier b35 log 4755); statement unchanged
- 2026-11-16 f-b36: inspect-agents counted entry written out as a full line with its gloss unchanged, so the counted line sits past the first 8; count +5 to +4
- 2026-11-16 m-b39: restored 0 Implementations lines that a lane collapsed into count lines under the old cap; 1 lane count line(s) merged into one
- 2026-11-16 m-b39: count-line entries rebuilt without cutting notes; entries the verifier removed (f-b35..m-b35) left out
- 2026-11-16 b43: refined with the Sauron verifier paper; statement unchanged
- 2026-11-16 f-fix-b39: test-line-ratchet-grants-piled-up detached (verifier fix-b39, log 6028); statement unchanged
- 2026-11-16 b56: supports relation to judge-grader-on-anchor-not-downstream added; added-detector-cut-tag-hack (evidence-) attached; statement unchanged
- 2026-11-16 b60: refined with the HumanLayer context-engineering essays; statement unchanged
- 2026-11-16 b64: refined with the CodeHealth token-cost study; statement unchanged
- 2026-11-16 b66: refined with the post-merge quality study of agent PRs; statement unchanged
- 2026-11-16 b69: refined with Desloppify; statement unchanged
- 2026-11-16 b70: refined with RLSQM; statement unchanged
- 2026-11-17 b70: refined with All Smoke, No Alarm; statement unchanged
- 2026-11-17 b70: refined with SNUTS.js; statement unchanged
- 2026-11-17 b71: refined with tsDetect; statement unchanged
- 2026-11-17 b73: refined with the agent-versus-human test quality paper; statement unchanged
- 2026-11-17 f-b71: verifier b71 (log 11023) and m-b71 (log 11513): eslint-plugin-playwright line moved here from gate-only-when-checks-pay, with its reason restored; statement unchanged
- 2026-11-17 b80: refined with ContextBench; statement unchanged
- 2026-11-18 b149: refined with the Desloppify repo study; statement unchanged
- 2026-11-18 f-b149: verifier b149 (log 19892): the b69 Desloppify note already carries the same score-as-goal choice; the earlier note on the same repository already holds this on the item, so one repository was cited twice; peteromallet__desloppify line removed; statement unchanged
- 2026-11-27 improving-the-harness closeout: relation why (to passing-code-still-erodes) revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-metadata-2026-11-27.json); relation why (to self-correction-needs-external-signal) revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-metadata-2026-11-27.json); relation why (to grade-by-world-evidence) revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-metadata-2026-11-27.json); aliases revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
- 2026-11-27 p: owner accepted proposal keep-detectors-out-of-the-objective@improving-the-harness-walkthrough-2026-11-27; statement replaced
- 2026-11-27 improving-the-harness closeout: display name revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled; Implementations line (notes/items/gh-mskelton-eslint-plugin-playwright.md) policy note appended per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-metadata-2026-11-27.json), applied after the accepted statement was pulled, as deferred for the body cap.
