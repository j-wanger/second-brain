---
name: A reviewer given only the diff misses what lies outside it
aliases: [diff-only review, out-of-diff context, patch-only reviewer]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: checker-sees-intent-not-code, type: overlaps, why: "shared: give a reviewer intent and interface, not only code; differs: that one is a checker inheriting the code's bugs, this one a reviewer lacking context outside the change"}
---
A reviewer given only a change's diff misses defects whose needed knowledge lies outside it, such as usability or how the feature is meant to work. Give it the intent and interface; adding raw file content can lower review scores.

## Implementations
- notes/items/arxiv-org-abs-2603-11078.md: reviewer recall dropped where the needed knowledge lived outside the diff (usability, functional suitability), which argues for giving reviewers intent and interface, not just the diff (no numbers in the note)
- sources/repos/BloopAI__vibe-kanban.md: the review prompt names each repo's base commit and the git diff command rather than pasting the diff, and can resume the authoring session (unmeasured)
- sources/repos/BloopAI__vibe-kanban.md: the PR review tool attaches the authoring agent's conversation, matched by branch and cut to user and assistant text, as reviewer context (unmeasured)
- sources/repos/FoundryHQ-AI__swe-prbench.md: SWE-PRBench grades task difficulty by where the human-raised issue lives: in the diff, in unchanged code of changed files, or in a file outside the diff (unmeasured)
- sources/repos/bmad-code-org__BMAD-METHOD.md: BMAD-METHOD's triage now reads surrounding source (call sites, guards) before rating severity, after judging from the diff hunk alone over-rated unreachable findings (changelog #2523, unmeasured)

## History
- 2026-11-17 f-fix-b75: created (verifier fix-b75, log 12041): f-b74's store_gap said no idea states this, which makes the outcome new; CR-Bench line moved here from checker-sees-intent-not-code
- 2026-11-17 b83: ai-review-gave-no-knowledge-transfer (evidence+) attached from Zhong et al.; statement unchanged
- 2026-11-17 b89: Implementations line from the vibe-kanban repo note
- 2026-11-17 b89: second Implementations line from the vibe-kanban repo note
- 2026-11-17 b94: refined with SWE-PRBench; diff-only-beat-more-review-context attached as evidence-; statement reworded so it no longer settles that added context helps
- 2026-11-17 b117: refined with the BMAD-METHOD repo study; statement unchanged
- 2026-11-18 c: tester-gets-app-description demoted to technique tester-gets-app-description, attached here (diff-only-review-misses-outside-knowledge decides that a checking agent gets "the intent and interface", not only the artifact; this applies it to a testing agent ("a short description of its features, key state and interaction surface, not only access to the running application").)
- 2026-11-23 b177: rule-judge-bench-catches-and-false-alarms (evidence+) attached from pi-warden; statement unchanged
