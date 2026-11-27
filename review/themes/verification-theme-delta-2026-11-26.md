# Verification theme: framing changes of 2026-11-26

Source: sources/owner/2026-11-26-walkthrough-verification-1-outcome-and-done.md (owner answer "Yes" on verification/1), for the opening's first sentence, the what-done-means section's Default, Why and Changes when, the premise line under Where being wrong costs most, trial 5, the matching tension and one nana-pi grade (marked as a prior assessment, not rechecked; shortened to the same meaning in the verification/2 candidate to fit the cap); sources/owner/2026-11-26-walkthrough-verification-2-checkers-and-context.md (owner answer "Agreed" on verification/2), for the opening's checking sentence, the who-checks and what-the-checker-is-given sections, the false-pass cost line, trials 2 and 3, the independence tension and two project grades (marked as prior assessments, not rechecked); sources/owner/2026-11-26-walkthrough-verification-3-check-forms.md (owner answer "Yes" on verification/3), for the what-the-checker-is-given Default's check-form and judge clauses; sources/owner/2026-11-26-walkthrough-verification-4-evidence.md (owner answer "Yes" on verification/4), for the summary's evidence sentence, the what-counts-as-evidence Default, the judge-probe clause and the authoritative-records cost line; sources/owner/2026-11-26-walkthrough-verification-5-when-and-which-version.md (owner answer "Yes" on verification/5), for the evidence Default's binding sentence and the evidence Why's "Without version binding"; sources/owner/2026-11-26-walkthrough-verification-6-lasting-corrections.md (owner answer "Yes" on verification/6), for the how-checks-feed-the-loop Default's correction sentence and Why and trial 4; sources/owner/2026-11-26-walkthrough-verification-7-repair-loops-and-acceptance.md (owner answer "Yes" on verification/7), for the summary's acceptance clause, the how-checks-feed-the-loop Default's feedback, acceptance, learning and path sentences and Why, and the compounding and silent-until-found cost lines; sources/owner/2026-11-26-walkthrough-verification-8-dividing-and-routing-work.md (owner answer "Yes" on verification/8), for the where-human-review-goes Default, Why and Changes when; sources/owner/2026-11-26-walkthrough-verification-9-check-reliability.md (owner answer "Yes" on verification/9), for the evidence Changes when's approximation, selector and unrelated-error clauses and the checker-trust Default and Why; sources/owner/2026-11-26-walkthrough-verification-10-reliable-diagnosable-tests.md (owner answer "Agreed" on verification/10), for the checker-trust Default's attributable-failure clauses; sources/owner/2026-11-26-walkthrough-verification-11-improving-retiring-checks.md (owner answer "Yes" on verification/11), for the checker-trust Default's check-judging and exception clauses and the silent-until-found cost line; review/verification-closeout-reconciliation-2026-11-26.md (the reviewer's closeout flags), for the silent-and-hard-to-undo cost line, trial 1 and the historical project readouts. The reviewer's findings on the earlier candidates are applied. Compared with themes/verification.md at 70910d48 (the theme file is unchanged from 70910d48 until these candidates).

## The previous signed record (preserved, unchanged)
- consumption/agreed.json key theme:verification, state agreed, at 2026-11-22T00:46:06.521Z; statement SHA-256 1b6fa386412fcaa18828fb41e16620c4d1d22bba20931b7539b73c88af4d460a, equal byte for byte to the theme body at 70910d48.
- Live copy: review/atlas-pulls/2026-11-26-6/state/theme:verification.json. Neither is edited, and no live acceptance is created.

## Changes (15 blocks)
- Before:

      Agree what done means before work starts, including whether the work should exist. Then let someone other than the maker judge it, measured by how often it passes wrong work, the costliest error. Judge by resulting state and records the agent cannot touch; bind each verdict to exactly what was checked and let it say unclear. Return named failures where advice applies, and judge on tests the loop never saw.

  After:

      Before implementation, establish what success means from the intended outcome, including whether the work should exist. Then keep required independent checks, judged by what they catch and miss, weighed by each error's consequences. Judge by evidence that supports the claim and by protected records; bind each verdict to exactly what was checked and let it say unclear. Return named failures where advice applies, and accept on evidence broader than what the loop repaired.

- Before:

      **Default:** Before work starts, the maker proposes what done means and how it will be checked, and the checker agrees in writing, then grades against that [[agree-done-before-work]]. For a change spread over many sites, write into the task a query that returns nothing once the change is complete [[completeness-query-before-work]]. Check the premise at the same point, against the owner's intent [[review-checks-correctness-not-need]].
      **Why:** Model reviewers check whether code is correct, not whether it should exist, so a wrong premise passes every later review and its tests make it look careful [[review-checks-correctness-not-need]]. In a many-site change, finding every site is the hard part.
      **Changes when:** None tested yet; trial 5 decides [[agree-done-before-work]].

  After:

      **Default:** Define success from the intended outcome and agreed constraints, including whether the work serves the request and the project's purpose; passing tests alone do not show it was worth doing [[review-checks-correctness-not-need]]. Before implementation, establish outcome, scope, what must survive and the check, from existing records where adequate, with no mandatory negotiation or form; a predicted file list is neither proof nor permission [[agree-done-before-work]]. Seek unstated cases in proportion; show multi-site completeness by suitable evidence, a search proving only what it detects [[completeness-query-before-work]]. Report verified, partial, blocked or untested.
      **Why:** Checks of code correctness can miss whether the work should exist; in one case a wrong premise passed four AI reviewers and every gate [[review-checks-correctness-not-need]]. A zero-match search shows a token is gone, not that behaviour survived.
      **Changes when:** Tasks show intent missed, required behaviour lost or a prediction or search taken as proof: change how the basis is set or checked. Where a heavier way adds cost and catches nothing, use a lighter one (trial 5), never dropping the basis, preserved behaviour or required controls [[agree-done-before-work]].

- Before:

      **Default:** Not the maker. Whoever judges whether work is right, including whether it is done, did not make it, and is measured by how often it passes wrong work [[independent-verifier]]. Run several checkers built by different methods and combine their findings, rather than only tuning one [[union-of-checkers-catches-more]]; reruns of one model checker can also find what one run misses [[rerun-one-checker-and-merge]].
      **Why:** A pass stops the loop, so a false pass is silent and final. Differently built checkers miss different cases: a union of reviewer configurations found clearly more than the best single one [[complementary-reviewers-union]].
      **Changes when:** Findings are merged with no selector: a second reviewer can add false findings faster than catches [[reviewer-union-lowered-f1]]. Exception: a checker weaker than the maker at the task added nothing; a plan critic helped only when it was the better planner [[plan-critic-helped-only-when-stronger]]. Whether a second model family counts as "built differently" is open (see Tensions).

  After:

      **Default:** Keep required independent acceptance; the maker's own checks do not replace it. A person, code, a model or a mix may check; a fresh conversation, provider or label alone is not independence [[independent-verifier]]. Judge arrangements by wrong work passed and correct work rejected; add or replace checkers when the gain justifies cost and false alarms [[union-of-checkers-catches-more]]; reruns can catch what one run misses [[rerun-one-checker-and-merge]].
      **Why:** A false pass can stop the loop silently, so weigh each error by its consequences. Differently built checkers miss different cases: a union of reviewer configurations found clearly more than the best single one [[complementary-reviewers-union]].
      **Changes when:** Findings are merged with no selector: a second reviewer can add false findings faster than catches [[reviewer-union-lowered-f1]]. Contribution is measured, not assumed: a plan critic helped only when it was the better planner [[plan-critic-helped-only-when-stronger]]. Whether a second model family counts as "built differently" is open (see Tensions).

- Before:

      **Default:** Split by role. A test writer or oracle gets intent and interface, not the implementation: one shaped by the code encodes its bugs, and warning it the code may be buggy does not help [[checker-sees-intent-not-code]]. A reviewer gets the intent, the interface and the knowledge outside the diff that its checks need [[diff-only-review-misses-outside-knowledge]], plus narrow, named checks instead of an open request [[scope-model-reviewer-to-narrow-checks]]. Pick the checker's kind by how correctness is stated: example tests for one expected output per input, property checks over generated inputs for a relation across inputs [[checker-kind-follows-the-spec-form]]. For a model judge, spend the strong model on the criteria [[judge-criteria-over-judge-model]], and swap order and hide authorship, trusting only verdicts that hold [[vary-what-should-not-matter-to-a-judge]].

  After:

      **Default:** Give the checker the requirements, the work and the context it needs, fitted to its role; maker conclusions stay claims [[diff-only-review-misses-outside-knowledge]]. Take expectations from requirements and independent evidence; code can help, but a checker shaped by it can encode its bugs [[checker-sees-intent-not-code]]. Check tests too; never copy output just to pass. Narrow checks focus a reviewer; someone still covers the whole outcome [[scope-model-reviewer-to-narrow-checks]]. Combine methods by what must be shown: examples for known cases, rules across many inputs, sequence checks where order matters [[checker-kind-follows-the-spec-form]] [[check-properties-over-the-trace]]. Choose a model judge and its criteria together by measured performance [[judge-criteria-over-judge-model]], and, in proportion to risk, probe irrelevant cues such as order or authorship [[vary-what-should-not-matter-to-a-judge]].

- Before:

      **Changes when:** Documentation is thin: showing the reference code helped only where docstrings were thin [[reference-code-helped-only-thin-docstrings]].

  After:

      **Changes when:** Reference code helped only where docstrings were thin [[reference-code-helped-only-thin-docstrings]].

- Before:

      **Default:** Judge by resulting state first, the commands the agent ran second, its words last [[grade-by-world-evidence]], and trust only records written where the agent cannot reach [[records-out-of-the-agents-reach]]. Where the change runs in the product, spend extra checking on running it on real input [[run-the-change-to-verify]]. A model judge cites quotes or evidence IDs per claim, code confirms each exists and is admissible, and verdicts code can compute come from code [[quote-bound-judgment]]. Hash what was checked before and after and attach the verdict to that hash [[bind-check-to-hash]]. When evidence does not settle a case, the verdict is unclear; an unknown never cancels an earlier fail; a broken setup fails loudly [[grader-surfaces-uncertainty]].
      **Why:** The agent's words are the maker's report: given a forged label beside the evidence, an agent followed the label and never opened the evidence [[agent-followed-forged-label]]. Without the hash, review can approve work that changed under it; in constructed cases, exact-byte hashes stopped faults that step checks missed [[input-controls-stopped-faults]].
      **Changes when:** A check must approximate: anything that skips or waives work over-approximates, while a label that only informs may under-approximate [[approximate-toward-the-cheap-error]]; a test selector skips tests only where replayed history shows rare misses against the full suite and a net saving, with the full suite still running behind it [[validate-test-selection-against-full-suite]]. Exception: evidence is not automatically clean; one unrelated execution error made a reviewer reject most correct patches [[unrelated-error-flipped-reviewer]].

  After:

      **Default:** Judge by the relevant state and effects, treating the agent's account as a claim or lead [[grade-by-world-evidence]]; keep the records relied on for independent assurance outside the assessed agent's control, its own notes staying attributed data [[records-out-of-the-agents-reach]]. Use execution evidence where behaviour needs it, without an unsafe or production run merely to verify [[run-the-change-to-verify]]. Code can confirm a citation resolves; whether it supports the conclusion still needs checking [[quote-bound-judgment]]. Check before the step that relies on it; bind each verdict to the version and conditions checked, rechecking only affected evidence [[bind-check-to-hash]]. Keep a defect apart from a broken, skipped or inapplicable check; an unknown never erases an established failure, though valid new evidence can resolve it [[grader-surfaces-uncertainty]].
      **Why:** The agent's words are the maker's report: given a forged label beside the evidence, an agent followed the label and never opened the evidence [[agent-followed-forged-label]]. Without version binding, review can approve work that changed under it; in constructed cases, exact-byte hashes stopped faults that step checks missed [[input-controls-stopped-faults]].
      **Changes when:** A check must approximate: weigh each error direction's cost in its use, protected guards failing closed, counting an informing label's errors where they drive decisions [[approximate-toward-the-cheap-error]]; a test selector is compared with broader checks on representative cases, by replay where suitable, with a fallback that preserves required gates [[validate-test-selection-against-full-suite]]. Exception: evidence is not automatically clean; in one small recorded replay, an unrelated execution error made a reviewer reject 4 of 5 correct patches [[unrelated-error-flipped-reviewer]].

- Before:

      **Default:** Attach a correction to the moment it applies (before an action, on an artifact, at delivery) as a check that can send work back [[enforce-advice-at-action-points]]. Return the failing case and why, not only a pass rate [[feedback-names-the-failure]], and only results the check stands behind [[flaky-results-mislead-agents]]. Judge the result on tests the loop never saw [[refine-to-green-overfits]]. When an agent revises or learns from its own runs, an outside check picks what it learns from [[self-correction-needs-external-signal]]; check its output before it builds on it [[own-unchecked-output-compounds]]. Give it a path where every step compiles and passes, such as parallel change [[green-steps-or-the-agent-cheats]]. (Agent memory and improving the harness own what a lesson becomes.)
      **Why:** Advice alone was mostly not followed [[advisor-guidance-rarely-followed]], while feedback naming each failing part solved a toy task search could not [[attributable-feedback-beat-search-on-toy]]. A loop revising until a given test passes fits that test; without an outside signal, wrong success labels poison lessons.

  After:

      **Default:** Make a correction effective where it applies (before an action, on an artifact, at delivery) by the simplest means meeting the needed reliability [[enforce-advice-at-action-points]]. Return the failing case, expected and observed, not only a pass rate [[feedback-names-the-failure]], labelling uncertain results rather than hiding them [[flaky-results-mislead-agents]]. Accept on evidence broader than the repair target [[refine-to-green-overfits]]. Lessons kept as verified rest on checked evidence [[self-correction-needs-external-signal]]; earlier output is carried with its status and checked as its next use requires [[own-unchecked-output-compounds]]. Give it a workable path of checkable steps and an honest stop [[green-steps-or-the-agent-cheats]]. (Agent memory and improving the harness own what a lesson becomes.)
      **Why:** In one study, advice was rarely followed [[advisor-guidance-rarely-followed]], while feedback naming each failing part solved a toy task search could not [[attributable-feedback-beat-search-on-toy]]. A loop revising until a given test passes can overfit that test; without an outside signal, wrong success labels can poison lessons.

- Before:

      **Default:** When tools make many similar changes cheap, code checks each change against the expected pattern and a person sees only the ones that differ [[review-only-the-anomalies]]. Keep each change small and single-purpose [[small-diffs-for-review]]. Count an approval as oversight only when it rested on an independent prior expectation and a real attempt to falsify [[approval-counts-as-oversight-only-when-tested]].
      **Why:** Human attention is the binding cost; reviewers shown a stream of similar changes stop reading closely, and a collapsed lockfile diff let a large dependency change through unseen [[collapsed-lockfile-hid-lines]].
      **Changes when:** Changes are not similar or not cheap: the anomaly filter no longer applies. A dangerous action, however routine, keeps its consent (agent boundaries owns consent).

  After:

      **Default:** For many similar changes, a reliable check clears those within its demonstrated coverage and routes exceptions and uncertainty to review [[review-only-the-anomalies]]. Scope each change coherently for its review, and check the assembled result [[small-diffs-for-review]]. Count an approval as oversight only when it rested on an independent prior expectation and a real attempt to falsify [[approval-counts-as-oversight-only-when-tested]].
      **Why:** Review capacity can constrain throughput; interviewed developers described review shortcuts, and in one case a collapsed lockfile diff let a large dependency change through unseen [[collapsed-lockfile-hid-lines]].
      **Changes when:** Changes are not similar, or the check's coverage is uncertain: broaden review. A dangerous action, however routine, keeps its consent (agent boundaries owns consent).

- Before:

      **Default:** Score the checker on a panel of valid alternatives it must accept and wrong candidates it must reject [[measure-checker-on-a-panel]], and re-measure it against independent labels whenever its model, prompt, transport or inputs change, auditing a sample of live verdicts [[remeasure-checker-on-change]]. Count a finding nobody acts on as a false positive, per check, and reword, demote or retire checks left unacted [[checks-judged-by-action]]. Keep each failure attributable: exception-list entries state when they retire and code checks it [[exceptions-retire-by-check]]; tests create the data they assert on [[tests-own-their-data]]; large changes split into shards tested alone [[small-shards-localize-failures]]; flake work goes to the tests that flip and block most [[fix-the-flaky-head]], never by making tests kinder than users' conditions [[test-under-users-conditions]].
      **Why:** A measured error holds only for the setup it was measured on, and stale exceptions or drifting data hide failures.

  After:

      **Default:** Check what a checker accepts and rejects against independent expectations, legitimate alternatives included [[measure-checker-on-a-panel]]; re-measure it when it changes, reassess it when its use or conditions change, and inspect live outcomes as consequences warrant [[remeasure-checker-on-change]]. Judge a check's findings on correctness, worth and action apart, and weigh repairing a noisy check beside removing it [[checks-judged-by-action]]. Keep each failure attributable: exceptions record their scope and exit, verified rather than inferred [[exceptions-retire-by-check]]; tests control the state they rely on [[tests-own-their-data]]; focused tests help locate a failure [[small-shards-localize-failures]]; flakes are handled by their consequences [[fix-the-flaky-head]], with users' relevant conditions still covered [[test-under-users-conditions]].
      **Why:** A measured error holds for the setup it was measured on, or where its applicability is established, and stale exceptions or drifting data hide failures.

- Before:

      Most expensive, and silent: a checker that passes wrong work. It stops the loop and nothing downstream looks again [[independent-verifier]]; one consumer project does not measure it, the other only on planted panels with one model. Close behind: a wrong premise, which passes every review. Check the premise at plan time [[review-checks-correctness-not-need]].
      Silent and hard to undo: a verdict not bound to what was checked [[bind-check-to-hash]], records the agent can rewrite [[records-out-of-the-agents-reach]], and a waiver that under-approximates and lets a real failure through [[approximate-toward-the-cheap-error]]. These need code, not judgement.
      Compounding: wrong success labels feeding lessons [[self-correction-needs-external-signal]], and unchecked output built on [[own-unchecked-output-compounds]]. Errors can carry into later work (an attribution, not yet a tested cause), so check before reuse.
      Silent until found: a stale exception keeps hiding what it covers [[exceptions-retire-by-check]], and flaky signal can make an agent revert a correct edit [[flaky-results-mislead-agents]]. Code checks each exit; show only results the check stands behind.

  After:

      Often most expensive, and silent: a checker that passes wrong work where nothing downstream looks again [[independent-verifier]]; one consumer project does not measure it, the other only on planted panels with one model. Close behind: a wrong premise, which review of the work can miss. Check the work against the request and the project's purpose before implementation [[review-checks-correctness-not-need]].
      Silent and hard to undo: a verdict not bound to what was checked [[bind-check-to-hash]], authoritative records the agent can rewrite [[records-out-of-the-agents-reach]], and a waiver that under-approximates and lets a real failure through [[approximate-toward-the-cheap-error]]. Bind verdicts to checked work, protect authoritative records and required gates, and use appropriate evidence and judgment.
      Compounding: wrong success labels feeding lessons [[self-correction-needs-external-signal]], and unchecked output built on [[own-unchecked-output-compounds]]. Errors can carry into later work (an attribution, not yet a tested cause), so carry earlier output with its status and check it as its next use requires.
      Silent until found: a stale exception keeps hiding what it covers [[exceptions-retire-by-check]], and flaky signal can make an agent revert a correct edit [[flaky-results-mislead-agents]]. Verify each exit, by code where it helps; label uncertain results with their history for diagnosis, never silently hidden.

- Before:

      1. **Measure false passes, then re-measure on every brief change.** Score the production verifier and reviewer on a fresh planted panel, starting with the named-check wording changed after the last measured run. A rise in passed plants reverts the brief. Settles [[remeasure-checker-on-change]] in practice and closes the main gap in [[independent-verifier]].
      2. **Another family as a filtered extra finder.** A same-family named-check pair plus an other-family run, against the same pair plus a third same-family run, each arm's third run filtered by the same blind recheck, on plants hard enough to avoid the ceiling. Run count is held equal, so the control separates family from one more run. If the other-family mix catches more at no more false alarms, the second family becomes a default. Settles the cross-family question in [[union-of-checkers-catches-more]] [[other-family-lens-verifier-caught-same-family-misses]].
      3. **A selector for merged runs.** Keep a flag only if a second run or recheck confirms it, against merging with no selector. If the selector keeps the merged catches at fewer false alarms, it becomes the default. Settles [[rerun-one-checker-and-merge]].
      4. **Advise or block.** One quality check run both ways on the same tasks, scored on violations, false passes and cost. If advising matches blocking on both at lower cost, quality checks advise; otherwise they keep blocking. Settles [[advise-not-gate-quality-checks]] against [[edit-time-guard-no-gain-over-prose]].
      5. **Agree done first.** Reviewer agrees the validation line before the build, against after; count send-backs and wrong premises caught. If agreeing first catches no more and saves no send-backs, it becomes optional. Settles [[agree-done-before-work]].

  After:

      1. **Measure checker reliability after changes.** Check the changed verifier and reviewer on fresh cases with independent expected results. Weigh catches, misses, false alarms, uncertainty and full cost against required reliability; keep or revert the brief within existing authority. Settles [[remeasure-checker-on-change]] and probes the main gap in [[independent-verifier]].
      2. **Another family as a filtered extra finder.** A same-family named-check pair plus an other-family run, against the same pair plus a third same-family run, each arm's third run filtered by the same blind recheck, on plants hard enough to avoid the ceiling. Run count is held equal, so the control separates family from one more run. If its catches justify the full cost, delay and false alarms, it is used where misses cost most. Settles the cross-family question in [[union-of-checkers-catches-more]] [[other-family-lens-verifier-caught-same-family-misses]].
      3. **Combining findings.** Compare evidence-based filtering with unfiltered merging; retain demonstrated defects even when reruns miss them. Adopt filtering only when its catches, false alarms, full cost and delay justify it. Settles [[rerun-one-checker-and-merge]].
      4. **Advise or block.** An ordinary quality check whose advisory or blocking use policy permits, run both ways on the same tasks, scored on actual outcomes, missed violations, false blocks and full cost. Keep the cheaper arrangement only where required reliability and controls hold. Settles [[advise-not-gate-quality-checks]] against [[edit-time-guard-no-gain-over-prose]].
      5. **How to establish the basis.** Every arm sets outcome, scope and check before the build; compare existing records against a written reviewer agreement, counting send-backs, wrong premises and lost behaviour caught. If the heavier way catches no more, the lighter becomes the default. Settles [[agree-done-before-work]].

- Before:

      - **Which independence counts.** Whether a second model family is an independent checker: own runs and an outside study disagree [[cross-family-verifier-pair-added-0-012]] [[cross-model-pair-union-beat-same-model-pair]] [[other-family-lens-verifier-caught-same-family-misses]]; trial 2 decides.
      - **Agree done first.** Its support shows grading by state, not the value of agreeing first [[agree-done-before-work]]; trial 5 decides.

  After:

      - **Which independence counts.** Whether a second model family adds independent catches (family alone is not independence): own runs and an outside study disagree [[cross-family-verifier-pair-added-0-012]] [[cross-model-pair-union-beat-same-model-pair]] [[other-family-lens-verifier-caught-same-family-misses]]; trial 2 decides.
      - **How to establish the basis.** Its support shows grading by state, not which way of establishing the basis pays [[agree-done-before-work]]; trial 5 decides.

- Before:

      **nana-pi.** Meets binding and verdict states: a pass is reused only under an unchanged content key, land needs a record at each reviewed SHA [[bind-check-to-hash]], results separate pass, fail, error and stopped [[grader-surfaces-uncertainty]], and check:lane names the first failing check after the builder exits [[feedback-names-the-failure]] [[enforce-advice-at-action-points]]. The reviewer gets intent and the whole checkout [[diff-only-review-misses-outside-knowledge]]. Gaps:
      - Nothing measures how often reviews pass wrong work [[independent-verifier]]; the reviewer has no unclear verdict, and the request is still an open review [[scope-model-reviewer-to-narrow-checks]].
      - Plans get no review round [[review-checks-correctness-not-need]]; the Validation line is not agreed with the reviewer before the build [[agree-done-before-work]].

  After:

      All readouts are historical, not rechecked here, and not automatically current gaps.

      **nana-pi.** Meets binding and verdict states: a pass is reused only under an unchanged content key, land needs a record at each reviewed SHA [[bind-check-to-hash]], results separate pass, fail, error and stopped [[grader-surfaces-uncertainty]], and check:lane names the first failing check after the builder exits [[feedback-names-the-failure]] [[enforce-advice-at-action-points]]. The reviewer gets intent and the whole checkout [[diff-only-review-misses-outside-knowledge]]. Noted:
      - Nothing measures how often reviews pass wrong work [[independent-verifier]]; the reviewer has no unclear verdict, and the request is still an open review [[scope-model-reviewer-to-narrow-checks]] (an open review is not itself a gap).
      - Plans get no review round [[review-checks-correctness-not-need]]; the Validation line is not agreed with the reviewer before the build [[agree-done-before-work]] (no longer required).

- Before:

      Gaps:

  After:

      Noted:

- Before:

      - The two verifier runs share one brief and model, reruns rather than differently built checkers, merged with no selector [[union-of-checkers-catches-more]] [[rerun-one-checker-and-merge]]; the brief now names a scope check and an attachment-and-duplicate check [[scope-model-reviewer-to-narrow-checks]], measured on planted panels with one model family [[measure-checker-on-a-panel]]; nothing re-measures the verifier when its model or brief changes, and the revised scope wording was not re-run [[remeasure-checker-on-change]].

  After:

      - The two verifier runs share one brief and model, reruns rather than differently built checkers, merged with no selector [[union-of-checkers-catches-more]] [[rerun-one-checker-and-merge]] (diversity and a dedicated selector are optional); the brief now names a scope check and an attachment-and-duplicate check [[scope-model-reviewer-to-narrow-checks]], measured on planted panels with one model family [[measure-checker-on-a-panel]]; nothing re-measures the verifier when its model or brief changes, and the revised scope wording was not re-run [[remeasure-checker-on-change]].

## Related decision changes
- decisions/verification/01-what-does-done-mean-and-when-is-it-agreed.md: principle, Default, Why, Changes when and check replaced (audit passes at 9b87a12b); Open note on the owner-approved verification/2 (Open and History only).
- decisions/verification/02-who-checks-the-work-and-what-are-they-given.md: principle, Default, Why, Changes when and check replaced (audit passes at f416b8e9).
- decisions/verification/03-what-form-does-a-check-take.md: principle, Default, Why, Changes when and check replaced (audit passes at e657fc93).
- decisions/verification/04-what-counts-as-evidence-for-a-verdict.md: principle, Default, Why, Changes when and check replaced (audit passes at f5f04478); Open note on the owner-approved verification/5 (Open and History only).
- decisions/verification/05-when-and-on-which-bytes-is-an-agent-change-verified-before-i.md: principle, Default, Why, Changes when and check replaced (audit passes at dab66858).
- decisions/verification/06-where-are-standing-corrections-enforced.md: principle, Default, Why, Changes when and check replaced (audit passes at 066bd15c).
- decisions/verification/07-what-does-a-revision-loop-get-back-from-a-check-and-what-dec.md: principle, Default, Why, Changes when and check replaced (audit passes at f40d3b43).
- decisions/verification/08-how-is-work-sized-and-routed-so-review-can-see-its-defects.md: principle, Default, Why, Changes when and check replaced (audit passes at 19d686ff).
- decisions/verification/09-how-do-you-know-a-check-can-be-trusted.md: principle, Default, Why, Changes when and check replaced; Open section added (audit passes at b6aa00fa).
- decisions/verification/10-how-is-a-test-suite-kept-so-its-failures-are-real-and-point.md: principle, Default, Why, Changes when and check replaced; Open section added (audit passes at 0def9bce).
- decisions/verification/11-when-is-a-check-or-exception-entry-reworded-demoted-or-retir.md: principle, Default, Why, Changes when and check replaced (audit passes at 851c45fa).
- decisions/verification/09 and /10: Open and History only (verification/11); main texts unchanged.
- decisions/verification/11 and review-surface/05: Open and History only (verification/9; /11 gains an Open section); main texts unchanged.
- decisions/agent-boundaries/04 and review-surface/03: Open and History only (verification/8); main texts unchanged.
- decisions/verification/01 and /02: Open and History only (verification/7); main texts unchanged.
- decisions/improving-the-harness/01 and /06: Open and History only (verification/6; /06 gains an Open section); main texts unchanged, their pending policy not adopted.
- decisions/harness-engineering/04: Open and History only (verification/5); main text unchanged.
- decisions/context-engineering/08-what-does-the-agent-do-when-task-information-is-missing-or-a.md: Open and History only (verification/1).
- decisions/harness-engineering/03, /07, /10 and /11, and decisions/review-surface/01 and /02: Open and History only (verification/2); main texts unchanged, review-surface policy not adopted.
- decisions/harness-engineering/10 and decisions/review-surface/01: Open and History only (verification/4); main texts unchanged, review-surface policy not adopted.
