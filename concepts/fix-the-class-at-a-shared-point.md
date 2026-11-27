---
name: "Fix a shared cause once, where its cases pass through"
aliases: [class fix, shared-point fix]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: retry-only-on-the-cause, type: supports, why: "a class fixed at its cause leaves no failure for a retry to hide"}
  - {to: enforce-advice-at-action-points, type: borrows_from, why: "both move a fix from each case to the point every case passes through"}
  - {to: lesson-states-the-class-not-the-case, type: overlaps, why: "shared: handle the class once instead of each case; differs: that idea is about the text of a learned lesson or rule"}
---
When cases truly share a cause, a repair at a shared point they pass through, such as a common helper or runner, can fix them once. Similar symptoms are clues, not proof; local or coordinated fixes remain valid.

## Implementations
- notes/items/gh-nodejs-node-blob-main-test-common-tmpdir-js.md: Node's shared test temp-folder helper carries one cleanup class across 22 commits (unique folder per test, leave the folder before removal, retries for handle lag, loud failure) instead of each test fixing it (unmeasured)
- notes/items/gh-bmad-code-org-bmad-method.md: one review prompt copied verbatim into three skills, and another in three drifting variants (the case to avoid, unmeasured)
- notes/items/github-blog-open-source-git-highlights-from-git-2-54.md: ship one form of a guard, not two behind a version switch, which gives two paths to protect one file (unmeasured)
- sources/repos/KenSuh__open-agent-harness.md: the correction worker is told to remove each finding's failure mechanism, not only the reported line, because the next review matches findings by class (unmeasured)
- sources/repos/anthropics__oncall-kit.md: a one-off miss is corrected in the thread; a repeated miss is fixed once in the playbook file every diagnosis passes through (unmeasured)
- sources/repos/pnpm__pnpm.md: before a bug fix the agent checks the last 6 weeks of fixes to the same file, looking for earlier fixes that restored the same behaviour, a repeat-fix loop (unmeasured)
- sources/repos/razzant__ouroboros.md: BIBLE.md; a reminder holds a matter open but does not repair it, so when reminders pile up for one class that still recurs, the fix goes into the tooling or structure that produces it (unmeasured)
- sources/repos/slopus__happy.md: fix process docs when agents repeat a failure (unmeasured)
- sources/repos/wilsonzlin__fastrender.md: the planner classifies page failures by hotspot and splits workers by failure class, not one worker per page, since pages share root causes; a worker without a measurable delta is not done (unmeasured)

## History
- 2026-11-16 b37: created from Node's test/common/tmpdir.js; no idea covered fixing a recurring class at a shared point
- 2026-11-16 b43: evidence attached from Lam et al. 2020 (flaky-test reruns); statement unchanged
- 2026-11-16 b44: root-cause-without-location-sweep (technique) attached from Claude Code issue 78346; statement unchanged
- 2026-11-16 f-b45: BMAD copied-prompt line added (verifier b45, missed, log 6490); statement unchanged
- 2026-11-16 b63: ignore-stdin-at-the-launcher (technique) attached from Node issue 56537; statement unchanged
- 2026-11-16 b66: refined with the Git 2.54 config-hooks study; statement unchanged
- 2026-11-17 b97: refined with open-agent-harness; statement unchanged
- 2026-11-17 f-b114: oncall-kit line moved here from lesson-states-the-class-not-the-case (verifier b114, log 16018); statement unchanged
- 2026-11-18 b149: refined with the pnpm repo study; mine-fix-on-fix-hotspots (technique) attached; statement unchanged
- 2026-11-18 b151: Implementations line from the Ouroboros repo study; statement unchanged
- 2026-11-18 b156: Implementations line from the Happy repo study; statement unchanged
- 2026-11-18 b163: refined with the FastRender repo study; statement unchanged
- 2026-11-27 p: owner accepted proposal fix-the-class-at-a-shared-point@improving-the-harness-walkthrough-2026-11-27; statement replaced
- 2026-11-27 improving-the-harness closeout: display name revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
