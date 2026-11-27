# Improving the harness theme: framing changes of 2026-11-27

Source: sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md (owner answer "Yes" on improving-the-harness/1), for the summary's opening sentence, the triggers-and-fix section's heading, Default, Why and Changes when, the prioritization tension (agreed policy, limited comparative evidence for particular methods) and the nana-pi readout (marked a prior assessment against the earlier text, not rechecked). Compared with themes/improving-the-harness.md at dfbce0b3; each block's Before is an exact run of lines in that file and replacing them in order rebuilds the current file byte for byte (checked). The agreed theme record consumption/agreed.json theme:improving-the-harness is unchanged and no live acceptance is created.

## Changes (5 blocks)
- Before:

      Fix a recurring failure once, at the shared point every case passes through, and prefer reversible scaffold edits to weight edits. Score candidates with the agent that will run them; search on a denser score but accept on the strict one, never inside noise, and re-score earlier tasks. Keep detectors out of the reward and safety text out of the optimizer's reach. Put changes live in stages, and retire each aid per model once its failure stops.

  After:

      Act on a real need, risk or opportunity; fix the actual mechanism at a fitting scope; prefer reversible scaffold edits to weight edits. Score candidates with the agent that will run them; search on a denser score but accept on the strict one, never inside noise, and re-score earlier tasks. Keep detectors out of the reward and safety text out of the optimizer's reach. Put changes live in stages, and retire each aid per model once its failure stops.

- Before:

      ### Where to make the fix
      **Default:** When one failure class recurs across many cases, fix it once at the shared point every case passes through, such as a common helper or runner [[fix-the-class-at-a-shared-point]]. Inside a prompt or skill, locate the part behind the failure by contrasting actions in failing and passing runs, and edit only there [[localize-the-edit-site]]. Requests for change can also come from the agent: what it asks for in real sessions [[grow-the-harness-from-agent-asks]], or its own reports on set triggers [[agent-reports-its-own-failures]].
      **Why:** Failures repeat: after a session with a visible failure, the next one failed more often [[failures-repeat-across-sessions]]. Case-by-case fixes are re-derived each time, and rewrites from whole-run feedback fix one task and break others.
      **Changes when:** the failure has been seen once. One case earns a stored note, independent cases a shared rule [[lesson-reach-needs-independent-cases]] (agent memory owns single lessons). Whether the failure is the agent's at all, not the environment's or noise, is evaluation's call [[separate-environment-faults]].

  After:

      ### What triggers a change, and where to fix it
      **Default:** Start from a useful need, risk or opportunity: failures, rework, owner corrections and agent requests, but also successful approaches, new requirements and chances to simplify. Capture signals from existing records and attributed reports, automating where that helps [[close-the-production-loop]]; a report prompts investigation without proving its diagnosis. One credible irreversible or compounding failure gets prompt containment and investigation or a bounded trial; other work is weighed by consequence, and a clear correction need not wait to recur. An agent's request is evidence of a need, not a build order [[grow-the-harness-from-agent-asks]], as are its own reports on set triggers [[agent-reports-its-own-failures]]. Fix the actual mechanism at a fitting scope: a shared point where cases truly share a cause [[fix-the-class-at-a-shared-point]], otherwise local or coordinated fixes. Contrasting failing and passing runs is one way to find the part to edit [[localize-the-edit-site]], not a requirement.
      **Why:** Failures repeat: after a session with a visible failure, the next one failed more often [[failures-repeat-across-sessions]], though repetition alone does not show a shared cause. Copies of one rule drift apart [[rule-lists-in-three-places-drifted]], and in one study localized edits regressed fewer tasks than rewrites from whole-run feedback [[localized-skill-edits-fewer-regressions]].
      **Changes when:** cases only look alike: co-failure is a clue, not proof [[flaky-suite-runs-fail-together]]. For a learned lesson, one case earns a stored note and independent cases a shared rule [[lesson-reach-needs-independent-cases]] (agent memory owns single lessons). Whether the failure is the agent's at all, not the environment's or noise, is evaluation's call [[separate-environment-faults]].

- Before:

      - How to rank change requests by recurrence and cost (corrections, abandoned work, expected harm) is not in the store; failures do repeat [[failures-repeat-across-sessions]] (see the map).

  After:

      - Prioritizing change requests by consequence, recurrence, likely benefit and total cost is agreed, with no mandatory formula; comparative evidence for particular prioritization methods remains limited. Failures do repeat [[failures-repeat-across-sessions]] (see the map).

- Before:

      - **nana-pi**: project-templates meets [[fix-the-class-at-a-shared-point]]: templates/_shared is the one source of the working section and the three frontier seeds, pulled in by Jinja include, adopt-structure and nana-setup project. No other feature cites this theme.

  After:

      - **nana-pi** (a prior assessment against the earlier text, not rechecked): project-templates meets [[fix-the-class-at-a-shared-point]]: templates/_shared is the one source of the working section and the three frontier seeds, pulled in by Jinja include, adopt-structure and nana-setup project. No other feature cites this theme.

- Before:

      - 2026-11-18 p: signed off in the Atlas

  After:

      - 2026-11-18 p: signed off in the Atlas
      - 2026-11-27 (improving-the-harness/1 walkthrough): summary, the triggers-and-fix section, the ranking tension and the nana-pi readout aligned with the owner-approved decision (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md); the theme record is re-recorded at the theme closeout.
