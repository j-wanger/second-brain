# Verification theme: framing changes of 2026-11-26

Source: sources/owner/2026-11-26-walkthrough-verification-1-outcome-and-done.md (owner answer "Yes" on verification/1), for the opening's first sentence, the what-done-means section's Default, Why and Changes when, the premise line under Where being wrong costs most, trial 5, the matching tension and one nana-pi grade (marked as a prior assessment against the earlier agree-in-writing rule, not rechecked). The reviewer's preliminary findings (before implementation; the premise claim bounded to its one case; lightening never dropping the required basis, preserved behaviour or controls) are applied. Compared with themes/verification.md at 70910d48 (the theme file is unchanged from 70910d48 until this candidate).

## The previous signed record (preserved, unchanged)
- consumption/agreed.json key theme:verification, state agreed, at 2026-11-22T00:46:06.521Z; statement SHA-256 1b6fa386412fcaa18828fb41e16620c4d1d22bba20931b7539b73c88af4d460a.
- Live copy: review/atlas-pulls/2026-11-26-6/state/theme:verification.json. Neither is edited, and no live acceptance is created.

## Changes (6 blocks)
- Before:

      Agree what done means before work starts, including whether the work should exist.

  After:

      Before implementation, establish what success means from the intended outcome, including whether the work should exist.

- Before:

      **Default:** Before work starts, the maker proposes what done means and how it will be checked, and the checker agrees in writing, then grades against that [[agree-done-before-work]]. For a change spread over many sites, write into the task a query that returns nothing once the change is complete [[completeness-query-before-work]]. Check the premise at the same point, against the owner's intent [[review-checks-correctness-not-need]].
      **Why:** Model reviewers check whether code is correct, not whether it should exist, so a wrong premise passes every later review and its tests make it look careful [[review-checks-correctness-not-need]]. In a many-site change, finding every site is the hard part.
      **Changes when:** None tested yet; trial 5 decides [[agree-done-before-work]].

  After:

      **Default:** Define success from the intended outcome and agreed constraints, including whether the work serves the request and the project's purpose; passing tests alone do not show it was worth doing [[review-checks-correctness-not-need]]. Before implementation, establish outcome, scope, what must survive and the check, from existing records where adequate, with no mandatory negotiation or form; a predicted file list is neither proof nor permission [[agree-done-before-work]]. Seek unstated cases in proportion; show multi-site completeness by suitable evidence, a search proving only what it detects [[completeness-query-before-work]]. Report verified, partial, blocked or untested.
      **Why:** Model reviewers check whether code is correct, not whether it should exist; in one case a wrong premise passed four AI reviewers and every gate [[review-checks-correctness-not-need]]. A zero-match search shows a token is gone, not that behaviour survived.
      **Changes when:** Tasks show intent missed, required behaviour lost or a prediction or search taken as proof: change how the basis is set or checked. Where a heavier way adds cost and catches nothing, use a lighter one (trial 5), never dropping the basis, preserved behaviour or required controls [[agree-done-before-work]].

- Before:

      Close behind: a wrong premise, which passes every review. Check the premise at plan time [[review-checks-correctness-not-need]].

  After:

      Close behind: a wrong premise, which review of the work can miss. Check the work against the request and the project's purpose before implementation [[review-checks-correctness-not-need]].

- Before:

      **Agree done first.** Reviewer agrees the validation line before the build, against after; count send-backs and wrong premises caught. If agreeing first catches no more and saves no send-backs, it becomes optional.

  After:

      **How to establish the basis.** Every arm sets outcome, scope and check before the build; compare existing records against a written reviewer agreement, counting send-backs, wrong premises and lost behaviour caught. If the heavier way catches no more, the lighter becomes the default.

- Before:

      - **Agree done first.** Its support shows grading by state, not the value of agreeing first [[agree-done-before-work]]; trial 5 decides.

  After:

      - **How to establish the basis.** Its support shows grading by state, not which way of establishing the basis pays [[agree-done-before-work]]; trial 5 decides.

- Before:

      - Plans get no review round [[review-checks-correctness-not-need]]; the Validation line is not agreed with the reviewer before the build [[agree-done-before-work]].

  After:

      - Plans get no review round [[review-checks-correctness-not-need]]; the Validation line is not agreed with the reviewer before the build [[agree-done-before-work]] (a prior assessment against the earlier agree-in-writing rule, not rechecked; verification/1 no longer requires that agreement).

## Related decision changes
- decisions/verification/01-what-does-done-mean-and-when-is-it-agreed.md: principle, Default, Why, Changes when and check replaced; audit open.
- decisions/context-engineering/08-what-does-the-agent-do-when-task-information-is-missing-or-a.md: Open and History only (verification/1 now owner-approved and compatible); main text unchanged.
