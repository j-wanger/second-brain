---
name: Freeze each accepted stage so a retry redoes only the failing one
aliases: [checkpoint accepted work, stage checkpointing]
kind: pattern
parent: null
hubs:
  - {hub: repeated-mistakes, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: feedback-names-the-failure, type: bounds, why: "naming the failing stage without freezing passed work recovered nothing in the source's test"}
  - {to: fork-state-per-stage, type: overlaps, why: "shared: check the state after each stage; differs: that idea isolates stages to measure them, this one keeps passed work fixed so a retry starts from it"}
---
In a chained agent pipeline, check each stage when it finishes and freeze it once accepted, so a retry redoes only the stage that failed. One check at the end, even with many retries, may recover nothing.

## Implementations

- notes/items/gh-veriker-admit-only-what-rederives.md: the checkpointing arm accepts and freezes each of four chained stages; on resume the failing check's output is passed back (result in freezing-stages-beat-final-check)
- notes/items/abseil-io-resources-swe-book-html-ch23-html.md: on a broken build, rollback to the last green tree is preferred over fixing forward, and high-confidence culprits are rolled back automatically (unmeasured)
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: a generator builds the bug and functional tests first, and writes the constraint tests and fixes only after that half passes validation (unmeasured)
- notes/items/arxiv-org-abs-2608-24569.md: score a handoff or summary artifact separately from the endpoint, since a safe outcome can hide a damaged record later consumers reuse (unmeasured as a practice)
- sources/repos/GAIR-NLP__OpenSWE.md: OpenSWE's test-analysis agent writes guidance per stage agent (Dockerfile, eval script, retrieval) and the manager re-opens only agents given guidance, prefixed with who found the problem (unmeasured)
- sources/repos/Greenfuze__Spade.md: Spade validates each pipeline phase's store after the run and retries only that phase, up to 10 times, with the errors and a suggestion appended, clearing them on success (unmeasured)
- notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md: stages fire on a label in and write a label out, with send-back edges for a rejected plan, red CI, requested changes or a stall, so only the failing stage reruns (unmeasured)
- notes/items/arxiv-org-abs-2604-05278.md: Spec Kit Agents: spec, plan and task files can be internally coherent but wrong about the real repo (invented APIs, missing paths), so each stage boundary gets fixed checks outside the agent's own trajectory
## History
- 2026-11-16 f-b15: created from veriker admit-only-what-rederives (verifier b15: recovering a pipeline by freezing accepted work is a different claim from fork-state-per-stage, which isolates stages to measure them); freezing-stages-beat-final-check moved here as evidence+
- 2026-11-16 b32: refined with the Google SWE book ch. 23; statement unchanged
- 2026-11-16 b39: replay-passed-tests-as-noops and partial-rerun-never-merge-evidence (technique) attached from the Node.js test runner docs; statement unchanged
- 2026-11-16 b42: refined with the handoff blocker-erosion paper; statement unchanged
- 2026-11-16 b52: refined with the Cockroach Labs pipeline post; statement unchanged
- 2026-11-16 b54: intermediate-gold-edits-passed attached from TRAJEVAL; statement unchanged
- 2026-11-16 b56: refined with ReProAgent; statement unchanged
- 2026-11-16 f-b56: ReProAgent line removed (verifier b56, log 8533): its earlier stages are never checked, frozen or retried, so it is not an instance; statement unchanged
- 2026-11-17 b72: refined with Spec Kit Agents; stage-hooks-discover-and-validate (technique) and stage-validation-beat-discovery (evidence+) attached; statement unchanged
- 2026-11-17 b91: Implementations line from SWE-Gate
- 2026-11-17 b94: refined with the OpenSWE repo note; statement unchanged
- 2026-11-17 b94: refined with the Spade repo note; statement unchanged
