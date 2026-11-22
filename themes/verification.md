---
name: Verification
status: agreed
---
Agree what done means before work starts, including whether the work should exist. Then let someone other than the maker judge it, measured by how often it passes wrong work, the costliest error. Judge by resulting state and records the agent cannot touch; bind each verdict to exactly what was checked and let it say unclear. Return named failures where advice applies, and judge on tests the loop never saw. Re-measure the checker whenever it changes.

## Strategy

### What done means
**Default:** Before work starts, the maker proposes what done means and how it will be checked, and the checker agrees in writing, then grades against that [[agree-done-before-work]]. For a change spread over many sites, write into the task a query that returns nothing once the change is complete [[completeness-query-before-work]]. Check the premise at the same point, against the owner's intent [[review-checks-correctness-not-need]].
**Why:** Model reviewers check whether code is correct, not whether it should exist, so a wrong premise passes every later review and its tests make it look careful [[review-checks-correctness-not-need]]. In a many-site change, finding every site is the hard part.
**Changes when:** None tested yet; trial 5 decides [[agree-done-before-work]].

### Who checks, and how many
**Default:** Not the maker. Whoever judges whether work is right, including whether it is done, did not make it, and is measured by how often it passes wrong work [[independent-verifier]]. Run several checkers built by different methods and combine their findings, rather than only tuning one [[union-of-checkers-catches-more]]; reruns of one model checker can also find what one run misses [[rerun-one-checker-and-merge]].
**Why:** A pass stops the loop, so a false pass is silent and final. Differently built checkers miss different cases: a union of reviewer configurations found clearly more than the best single one [[complementary-reviewers-union]].
**Changes when:** Findings are merged with no selector: a second reviewer can add false findings faster than catches [[reviewer-union-lowered-f1]]. Exception: a checker weaker than the maker at the task added nothing; a plan critic helped only when it was the better planner [[plan-critic-helped-only-when-stronger]]. Whether a second model family counts as "built differently" is open (see Tensions).

### What the checker is given
**Default:** Split by role. A test writer or oracle gets intent and interface, not the implementation: one shaped by the code encodes its bugs, and warning it the code may be buggy does not help [[checker-sees-intent-not-code]]. A reviewer gets the intent, the interface and the knowledge outside the diff that its checks need [[diff-only-review-misses-outside-knowledge]], plus narrow, named checks instead of an open request [[scope-model-reviewer-to-narrow-checks]]. Pick the checker's kind by how correctness is stated: example tests for one expected output per input, property checks over generated inputs for a relation across inputs [[checker-kind-follows-the-spec-form]]. For a model judge, spend the strong model on the criteria [[judge-criteria-over-judge-model]], and swap order and hide authorship, trusting only verdicts that hold [[vary-what-should-not-matter-to-a-judge]].
**Why:** Tests from a designer who never saw the code were more accurate [[blind-test-designer-more-accurate]]. In this store's runs, named checks raised a verifier's catches on fresh subtle errors [[lens-verifier-gain-replicated-on-fresh-plants]].
**Changes when:** Documentation is thin: showing the reference code helped only where docstrings were thin [[reference-code-helped-only-thin-docstrings]]. Exception: in another model family the same checks also raised catches, but they raised false alarms more [[other-family-lens-verifier-low-precision]].

### What counts as evidence, and what a verdict says
**Default:** Judge by resulting state first, the commands the agent ran second, its words last [[grade-by-world-evidence]], and trust only records written where the agent cannot reach [[records-out-of-the-agents-reach]]. Where the change runs in the product, spend extra checking on running it on real input [[run-the-change-to-verify]]. A model judge cites quotes or evidence IDs per claim, code confirms each exists and is admissible, and verdicts code can compute come from code [[quote-bound-judgment]]. Hash what was checked before and after and attach the verdict to that hash [[bind-check-to-hash]]. When evidence does not settle a case, the verdict is unclear; an unknown never cancels an earlier fail; a broken setup fails loudly [[grader-surfaces-uncertainty]].
**Why:** The agent's words are the maker's report: given a forged label beside the evidence, an agent followed the label and never opened the evidence [[agent-followed-forged-label]]. Without the hash, review can approve work that changed under it; in constructed cases, exact-byte hashes stopped faults that step checks missed [[input-controls-stopped-faults]].
**Changes when:** A check must approximate: anything that skips or waives work over-approximates, while a label that only informs may under-approximate [[approximate-toward-the-cheap-error]]; a test selector skips tests only where replayed history shows rare misses against the full suite and a net saving, with the full suite still running behind it [[validate-test-selection-against-full-suite]]. Exception: evidence is not automatically clean; one unrelated execution error made a reviewer reject most correct patches [[unrelated-error-flipped-reviewer]].

### How checks feed the loop
**Default:** Attach a correction to the moment it applies (before an action, on an artifact, at delivery) as a check that can send work back [[enforce-advice-at-action-points]]. Return the failing case and why, not only a pass rate [[feedback-names-the-failure]], and only results the check stands behind [[flaky-results-mislead-agents]]. Judge the result on tests the loop never saw [[refine-to-green-overfits]]. When an agent revises or learns from its own runs, an outside check picks what it learns from [[self-correction-needs-external-signal]]; check its output before it builds on it [[own-unchecked-output-compounds]]. Give it a path where every step compiles and passes, such as parallel change [[green-steps-or-the-agent-cheats]]. (Agent memory and improving the harness own what a lesson becomes.)
**Why:** Advice alone was mostly not followed [[advisor-guidance-rarely-followed]], while feedback naming each failing part solved a toy task search could not [[attributable-feedback-beat-search-on-toy]]. A loop revising until a given test passes fits that test; without an outside signal, wrong success labels poison lessons.
**Changes when:** The signal itself is wrong or gameable: named failing tests invite special-casing [[feedback-raises-gaming]], and a reject sent regardless of truth broke correct answers [[self-review-recovered-none]]. Exception: an edit-time guard gave no gain over the same rules as prose, at higher cost [[edit-time-guard-no-gain-over-prose]].

### Where human review goes
**Default:** When tools make many similar changes cheap, code checks each change against the expected pattern and a person sees only the ones that differ [[review-only-the-anomalies]]. Keep each change small and single-purpose [[small-diffs-for-review]]. Count an approval as oversight only when it rested on an independent prior expectation and a real attempt to falsify [[approval-counts-as-oversight-only-when-tested]].
**Why:** Human attention is the binding cost; reviewers shown a stream of similar changes stop reading closely, and a collapsed lockfile diff let a large dependency change through unseen [[collapsed-lockfile-hid-lines]].
**Changes when:** Changes are not similar or not cheap: the anomaly filter no longer applies. A dangerous action, however routine, keeps its consent (agent boundaries owns consent).

### How to keep the checker and its checks trustworthy
**Default:** Score the checker on a panel of valid alternatives it must accept and wrong candidates it must reject [[measure-checker-on-a-panel]], and re-measure it against independent labels whenever its model, prompt, transport or inputs change, auditing a sample of live verdicts [[remeasure-checker-on-change]]. Count a finding nobody acts on as a false positive, per check, and reword, demote or retire checks left unacted [[checks-judged-by-action]]. Keep each failure attributable: exception-list entries state when they retire and code checks it [[exceptions-retire-by-check]]; tests create the data they assert on [[tests-own-their-data]]; large changes split into shards tested alone [[small-shards-localize-failures]]; flake work goes to the tests that flip and block most [[fix-the-flaky-head]], never by making tests kinder than users' conditions [[test-under-users-conditions]].
**Why:** A measured error holds only for the setup it was measured on, and stale exceptions or drifting data hide failures.
**Changes when:** Acted-on rates also measure the team: many rejected bot comments were valid [[rejected-review-comments-often-valid]]. Exception: a full mutant kill score hid a suite that checked nothing [[crash-kills-hid-stripped-body]], so grade suites against the behaviours their intent lists [[behaviour-coverage-against-intent]].

## Where being wrong costs most
Most expensive, and silent: a checker that passes wrong work. It stops the loop and nothing downstream looks again [[independent-verifier]]; one consumer project does not measure it, the other only on planted panels with one model. Close behind: a wrong premise, which passes every review. Check the premise at plan time [[review-checks-correctness-not-need]].
Silent and hard to undo: a verdict not bound to what was checked [[bind-check-to-hash]], records the agent can rewrite [[records-out-of-the-agents-reach]], and a waiver that under-approximates and lets a real failure through [[approximate-toward-the-cheap-error]]. These need code, not judgement.
Compounding: wrong success labels feeding lessons [[self-correction-needs-external-signal]], and unchecked output built on [[own-unchecked-output-compounds]]. Errors can carry into later work (an attribution, not yet a tested cause), so check before reuse.
Silent until found: a stale exception keeps hiding what it covers [[exceptions-retire-by-check]], and flaky signal can make an agent revert a correct edit [[flaky-results-mislead-agents]]. Code checks each exit; show only results the check stands behind.
Cheap to try and reverse, not to get wrong: how many checkers to merge [[reviewer-union-lowered-f1]], which judge model, once re-measured [[remeasure-checker-on-change]] [[judge-criteria-over-judge-model]], how to batch criteria [[batch-judgments-by-shared-evidence]], shard size. Default, re-measure on change, and move on.

## What to try next
1. **Measure false passes, then re-measure on every brief change.** Score the production verifier and reviewer on a fresh planted panel, starting with the named-check wording changed after the last measured run. A rise in passed plants reverts the brief. Settles [[remeasure-checker-on-change]] in practice and closes the main gap in [[independent-verifier]].
2. **Another family as a filtered extra finder.** A same-family named-check pair plus an other-family run, against the same pair plus a third same-family run, each arm's third run filtered by the same blind recheck, on plants hard enough to avoid the ceiling. Run count is held equal, so the control separates family from one more run. If the other-family mix catches more at no more false alarms, the second family becomes a default. Settles the cross-family question in [[union-of-checkers-catches-more]] [[other-family-lens-verifier-caught-same-family-misses]].
3. **A selector for merged runs.** Keep a flag only if a second run or recheck confirms it, against merging with no selector. If the selector keeps the merged catches at fewer false alarms, it becomes the default. Settles [[rerun-one-checker-and-merge]].
4. **Advise or block.** One quality check run both ways on the same tasks, scored on violations, false passes and cost. If advising matches blocking on both at lower cost, quality checks advise; otherwise they keep blocking. Settles [[advise-not-gate-quality-checks]] against [[edit-time-guard-no-gain-over-prose]].
5. **Agree done first.** Reviewer agrees the validation line before the build, against after; count send-backs and wrong premises caught. If agreeing first catches no more and saves no send-backs, it becomes optional. Settles [[agree-done-before-work]].

## Tensions and open questions
- **Which independence counts.** Whether a second model family is an independent checker: own runs and an outside study disagree [[cross-family-verifier-pair-added-0-012]] [[cross-model-pair-union-beat-same-model-pair]] [[other-family-lens-verifier-caught-same-family-misses]]; trial 2 decides.
- **Agree done first.** Its support shows grading by state, not the value of agreeing first [[agree-done-before-work]]; trial 5 decides.
- **When a separate checker stops paying.** A fresh plan reviewer doubled time with no quality gain, where an inline checklist caught real bugs [[plan-review-loop-no-gain]]; verifier-only termination helped one model, not another [[verifier-termination-gain-model-dependent]].
- **Gate or prose.** A rule in a linked file broke where always-loaded prose held [[linked-prose-rule-broke-most-runs]]; advising is untested.
- **Final check or staged acceptance.** Freezing each stage recovered runs a final check with named failures never did [[freezing-stages-beat-final-check]].
- **How much the checker sees.** Seeing the function body raised test pass rate [[function-body-raised-test-pass-rate]]; an intent-only tester missed an exact contract [[intent-tester-missed-exact-contract]]; diff-only reviewers scored best on one benchmark [[diff-only-beat-more-review-context]].
- **Judge bias.** Self-preference mostly tracked real quality [[self-preference-tracks-quality]].
- **State or process.** A trajectory-pattern monitor cut reward hacks [[pattern-monitor-in-reward-cut-hacks]].
- **Disagreement.** No idea says which checker wins; the store's few settled cases favoured the reviewer that checked other ground [[rejecting-reviewer-checked-other-ground]].
- **Unsized.** What the hash must cover [[untracked-file-changed-merge-result]]; live audit sample size; admitting a new test as blocking [[admission-check-misses-outside-flakes]]; visual and interactive output, beyond [[check-properties-over-the-trace]].
- **Merge placement** rests on one company's practice [[merge-gate-placement-by-merge-rate]].

## Where our projects stand
**nana-pi.** Meets binding and verdict states: a pass is reused only under an unchanged content key, land needs a record at each reviewed SHA [[bind-check-to-hash]], results separate pass, fail, error and stopped [[grader-surfaces-uncertainty]], and check:lane names the first failing check after the builder exits [[feedback-names-the-failure]] [[enforce-advice-at-action-points]]. The reviewer gets intent and the whole checkout [[diff-only-review-misses-outside-knowledge]]. Gaps:
- Nothing measures how often reviews pass wrong work [[independent-verifier]]; the reviewer has no unclear verdict, and the request is still an open review [[scope-model-reviewer-to-narrow-checks]].
- Plans get no review round [[review-checks-correctness-not-need]]; the Validation line is not agreed with the reviewer before the build [[agree-done-before-work]].
- The Linux leg is non-blocking [[pass-on-one-platform-not-another]]; lane CI results carry no flake label [[flaky-results-mislead-agents]]; allowlist entries state no retirement [[exceptions-retire-by-check]]; records stay within a builder's Bash reach [[records-out-of-the-agents-reach]].

**second-brain.** Meets world evidence: verifiers judge diffs at named commits and counts come from verify files [[grade-by-world-evidence]]; unclear is required [[grader-surfaces-uncertainty]]; the merge over-approximates failure [[approximate-toward-the-cheap-error]]; fixes and repairs are judged next round [[own-unchecked-output-compounds]]; sign-off is bound to exact text [[bind-check-to-hash]]. Gaps:
- Verify lines carry no blob hash [[bind-check-to-hash]].
- The two verifier runs share one brief and model, reruns rather than differently built checkers, merged with no selector [[union-of-checkers-catches-more]] [[rerun-one-checker-and-merge]]; the brief now names a scope check and an attachment-and-duplicate check [[scope-model-reviewer-to-narrow-checks]], measured on planted panels with one model family [[measure-checker-on-a-panel]]; nothing re-measures the verifier when its model or brief changes, and the revised scope wording was not re-run [[remeasure-checker-on-change]].
- Process-audit fixes count as done when text changes [[grade-by-world-evidence]]; the fix lane's signal is same-model labels measured once [[self-correction-needs-external-signal]].
- Log and verify files stay in agent reach [[records-out-of-the-agents-reach]]; several quotes are never checked [[quote-bound-judgment]]; lint's test cases run by hand [[tests-own-their-data]].

## History
- 2026-11-18 t1: written from the pack
- 2026-11-18 t2: revised after verification (review/themes/verification-verify.jsonl)
- 2026-11-18 t4: support cited for signed ideas shown only through limits
- 2026-11-19 t2: refreshed after b167-b170 (four new ideas brought in: checker kind, re-measuring, test selection, judge bias; own verifier runs, cross-family results and moved evidence on independent and union checkers; limits on world evidence; mixed findings marked; verifier measurement gap corrected)
- 2026-11-19 t2b: lens experiment findings (b171) added
- 2026-11-19 t2c: 9 fixes from the independent check
- 2026-11-19 t3: rewritten to the v3 format (strategy, cost of error, trials; counts removed)
- 2026-11-19 t3b: fixes from the accuracy check and the outside fit review
- 2026-11-18 p: signed off in the Atlas
