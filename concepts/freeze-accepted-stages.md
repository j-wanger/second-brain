---
name: Keep accepted stages so a retry redoes only what failed
aliases: [checkpoint accepted work, stage checkpointing]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: repeated-mistakes, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: feedback-names-the-failure, type: bounds, why: "naming the failing stage without freezing passed work recovered nothing in the source's test"}
  - {to: fork-state-per-stage, type: overlaps, why: "shared: check the state after each stage; differs: that idea isolates stages to measure them, this one keeps accepted work so a retry starts from it, reopening it when its inputs change"}
---
In a chained agent pipeline, check each stage when it finishes and keep it once accepted, so a retry redoes only what failed; reopen an accepted stage when its requirements, inputs, dependencies or environment change.

## Implementations

- notes/items/gh-veriker-admit-only-what-rederives.md: the checkpointing arm accepts and freezes each of four chained stages; on resume the failing check's output is passed back (result in freezing-stages-beat-final-check)
- notes/items/abseil-io-resources-swe-book-html-ch23-html.md: on a broken build, rollback to the last green tree is preferred over fixing forward, and high-confidence culprits are rolled back automatically (unmeasured)
- notes/items/arxiv-org-abs-2608-24569.md: score a handoff or summary artifact separately from the endpoint, since a safe outcome can hide a damaged record later consumers reuse (unmeasured as a practice)
- notes/items/cockroachlabs-com-blog-experiment-running-hospital-code.md: stages fire on a label in and write a label out, with send-back edges for a rejected plan, red CI, requested changes or a stall, so only the failing stage reruns (unmeasured)
- notes/items/arxiv-org-abs-2604-05278.md: Spec Kit Agents: spec, plan and task files can be internally coherent but wrong about the real repo (invented APIs, missing paths), so each stage boundary gets fixed checks outside the agent's own trajectory
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: constraint tests and fixes are written only after the bug and functional tests pass validation (unmeasured)
- sources/repos/GAIR-NLP__OpenSWE.md: a test-analysis agent writes guidance per stage agent and the manager re-opens only agents given guidance (unmeasured)
- sources/repos/Greenfuze__Spade.md: each phase's store is validated after the run and only that phase retries, up to 10 times, with the errors appended (unmeasured)
- +3 more like these: sources/repos/itsallcode__openfasttrace.md; sources/repos/open-compass__AgentCompass.md; sources/repos/voidzero-dev__vite-plus.md
- sources/repos/itsallcode__openfasttrace.md: each reverse-engineering phase runs its trace with an artifact-type whitelist, so it checks only that phase's links and later-phase gaps do not fail it (unmeasured)
- sources/repos/open-compass__AgentCompass.md: when only scoring failed, a retry restores the saved agent result and reruns scoring alone, so inference is not repeated (unmeasured)
- sources/repos/voidzero-dev__vite-plus.md: bug triage runs reproduce, diagnose, verify and fix as separate stages appending to one report; each is barred from the next one's work, and fix runs only when earlier stages support it (unmeasured)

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
- 2026-11-17 b118: refined with the AHE repo study; freeze-state-after-final-check attached; statement unchanged
- 2026-11-17 f-b118: AHE repo freeze line removed (verifier b118: the same freeze is stored as freeze-state-after-final-check from this repository); statement unchanged
- 2026-11-17 b133: refined with the OpenFastTrace repo study; statement unchanged
- 2026-11-18 b145: refined with the AgentCompass repo study; statement unchanged
- 2026-11-18 b162: refined with a second admit-only-what-rederives note; statement unchanged
- 2026-11-18 b162: refined with the Vite+ repo study; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21495): sources/repos/veriker__admit-only-what-rederives.md line removed: run_pipe.py is the same checkpointing arm the notes/items/gh-veriker-admit-only-what-rederives.md line already records; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to fork-state-per-stage)
- 2026-11-26 p: owner accepted proposal freeze-accepted-stages@he-walkthrough-2026-11-26; statement replaced
- 2026-11-26 harness-engineering closeout: name replaced with the reviewer-accepted display name (review/harness-engineering-4-idea-rewordings-2026-11-26.md) after the signed rewording was accepted and pulled (33b07141)
