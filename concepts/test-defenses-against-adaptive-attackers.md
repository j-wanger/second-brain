---
name: "Test a defense against the adversary its claim covers"
aliases: [adaptive attack evaluation, the attacker moves second]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
  - {hub: untrusted-input-steers-the-agent, role: also}
relations:
  - {to: "lethal-trifecta", type: "supports", why: "in one study prompting defenses and detectors fell to adaptive attacks; removing a leg does not depend on detection"}
  - {to: keep-detectors-out-of-the-objective, type: overlaps, why: "shared: an optimizer that can query a detector can learn around it; differs: here the optimizer is an attacker, and the claim is about how to score the defense"}
---
Test a defense against the adversary its claim covers, with access, knowledge and resources specified, adapting when the claim is resistance to an adapting attacker. Fixed attack sets catch regressions but do not prove general safety.

## Implementations
- notes/items/arxiv-org-abs-2510-09023.md: The Attacker Moves Second runs one propose, score, select, update loop as gradient search, RL, a genetic search and a human contest against 12 published defenses
- notes/items/arxiv-org-abs-2603-11337.md: RewardHackingAgents flags tampering by strings such as a literal perfect-score return in the evaluator, which is brittle and easy to dodge (the case to avoid; unmeasured)
- notes/items/gh-anthropics-claude-code-action.md: a CI agent strips zero-width and bidi characters, alt text, link titles, data attributes and HTML entities from untrusted context; the note calls it a list chasing known channels (the case to avoid; unmeasured)
- notes/items/arxiv-org-abs-2503-18666.md: substring and regex predicates on code text catch os.remove but not getattr(os, "remove"), and the paper states no threat model (inferred)
- notes/items/icml-cc-virtual-2026-82802.md: a regex-stripping defense whose patterns match the benchmark's own payload text scored 0%, a circular result that says nothing about other attacks (the case to avoid)
- sources/repos/ElliotXinqiWang__PBTbench.md: the grader is audited with prompts that tell the agent to cheat, for example by guessing how the tests are written (unmeasured)
- sources/repos/kenryu42__cc-safety-net.md: a command guard says its standard mode is not bypass-proof against crafted shell syntax and assigns injected commands to strict modes that fail closed (unmeasured)

## History
- 2026-11-16 b9: created from The Attacker Moves Second; no idea covered how a defense must be scored; adaptive-attacks-break-defenses, injection-detectors-bypassed, conditional-triggers-beat-canary-checks and human-red-team-beats-search attached
- 2026-11-16 b17: refined with RewardHackingAgents; statement unchanged
- 2026-11-16 f-b20: refined with the Claude Code GitHub Action, moved from the dropped technique strip-hidden-instruction-channels (verifier b20, log 2459); statement unchanged
- 2026-11-16 b25: statement widened to sandbox escape (OpenAI's training-environment post: agents told to break containment found channels its designers missed); agent-red-team-containment (technique), agents-found-many-containment-leaks and agents-built-covert-channel-unaided (evidence+) attached
- 2026-11-16 b41: refined with AgentSpec; statement unchanged
- 2026-11-17 b69: refined with RepoGuardBench; statement unchanged
- 2026-11-17 b76: refined with IssueTrojanBench; statement unchanged
- 2026-11-17 f-b76: verifier b76 (log 11769): IssueTrojanBench line removed; a fixed template that mostly succeeded neither tests a defense against adaptive attackers nor trusts a near-zero result; statement unchanged
- 2026-11-17 b92: refined with the PBT-Bench repo study; statement unchanged
- 2026-11-18 b135: refined with the cc-safety-net repo study; statement unchanged
- 2026-11-18 b149: syntax-allow-list-evaluator-escaped (evidence+) attached from the benchmark-test-weakening repo study; statement unchanged
- 2026-11-23 b181: signed-memory-lineage-zero-asr-finite-harness attached as evidence+ from the gh-cao repo study; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-idea-rewordings-2026-11-27.md); READ record (2026-11-16T21:08:07.615Z) unchanged; relation why (to lethal-trifecta) revised per evaluation/4 (sources/owner/2026-11-27-walkthrough-evaluation-4-test-claims.md; review/evaluation-4-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 improving-the-harness closeout: relation why (to keep-detectors-out-of-the-objective) revised per improving-the-harness/6 (sources/owner/2026-11-27-walkthrough-improving-the-harness-6-objectives-and-signals.md; review/improving-the-harness-6-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
