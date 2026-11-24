---
id: verification/5
theme: verification
question: How checks feed the loop
status: proposed
ideas:
- advise-not-gate-quality-checks
- enforce-advice-at-action-points
- feedback-names-the-failure
- flaky-results-mislead-agents
- green-steps-or-the-agent-cheats
- merge-gate-placement-by-merge-rate
- own-unchecked-output-compounds
- refine-to-green-overfits
- revise-self-tests-or-code
- self-correction-needs-external-signal
loose:
- merge-gate-placement-by-merge-rate
---
**Default:** Attach a correction to the moment it applies (before an action, on an artifact, at delivery) as a check that can send work back [[enforce-advice-at-action-points]]. Return the failing case and why, not only a pass rate [[feedback-names-the-failure]], and only results the check stands behind [[flaky-results-mislead-agents]]. Judge the result on tests the loop never saw [[refine-to-green-overfits]]. When an agent revises or learns from its own runs, an outside check picks what it learns from [[self-correction-needs-external-signal]]; check its output before it builds on it [[own-unchecked-output-compounds]]. Give it a path where every step compiles and passes, such as parallel change [[green-steps-or-the-agent-cheats]]. (Agent memory and improving the harness own what a lesson becomes.)
**Why:** Advice alone was mostly not followed [[advisor-guidance-rarely-followed]], while feedback naming each failing part solved a toy task search could not [[attributable-feedback-beat-search-on-toy]]. A loop revising until a given test passes fits that test; without an outside signal, wrong success labels poison lessons.
**Changes when:** The signal itself is wrong or gameable: named failing tests invite special-casing [[feedback-raises-gaming]], and a reject sent regardless of truth broke correct answers [[self-review-recovered-none]]. Exception: an edit-time guard gave no gain over the same rules as prose, at higher cost [[edit-time-guard-no-gain-over-prose]].

## History
- 2026-11-23: extracted verbatim from themes/verification.md section 5; ideas placed by the principles dry run (review/principles/)
