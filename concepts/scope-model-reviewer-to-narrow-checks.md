---
name: Narrow checks focus a model reviewer; the whole outcome still needs cover
aliases: [narrow review bot, checklist reviewer]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
---
Narrow named checks can focus a model reviewer better than an open request; interactions, completeness and intended outcome still need covering.

## Implementations
- notes/items/arxiv-org-abs-2604-03196.md: a study of review bots on agent pull requests closes with practitioner advice to give review bots narrow checks rather than general review (unmeasured; the study's own comment-quality measure is a keyword proxy)
- sources/repos/VirtusLab__orca.md: each reviewer prompt's closing line states what it should not review, to keep reviewers out of each other's territory and avoid duplicate findings (design record, unmeasured)
- sources/repos/continuedev__continue.md: review checks are markdown prompts kept in the repo, each one concern, such as AI slop in the changed files, editing at most one file and doing nothing if clean (unmeasured)
- sources/repos/coldteadotai__abide.md: the compile guide phrases each judge question as an existence check on the added lines, since a vague whole-hunk question scores about 0.4 on everything and never fires (unmeasured)
- sources/repos/google__elephant-goldfish-model.md: each reviewer persona states its false positives (planned files are not missing references, general terms are not jargon) and says when it has nothing to report; documents split at a standard header go to different reviewer sets (unmeasured)
- sources/repos/javierbrea__eslint-plugin-boundaries.md: a PR review skill runs three named perspectives (issue fit, correctness, architecture) as parallel subagents, drops low-confidence findings and posts only as a comment, leaving the verdict to the maintainer (unmeasured)
- sources/repos/rfa-rodrigo__SDD---Template.md: a read-only reviewer audits each stage's artifact against a closed, numbered defect list (8 to 22 items); no defect found is the expected answer (unmeasured)

## History
- 2026-11-17 f-b83: created (verifier b83, missed, log 12746): b83's store_gap said no idea covers scoping a model reviewer to narrow checks, which makes the outcome new, not none; unmeasured practitioner advice; placed in unchecked-verdicts
- 2026-11-17 f-b108: refined with Orca's negative-scope closing line, moved from path-scoped-reviewer-rules (verifier b108, log 15403); statement unchanged
- 2026-11-17 b120: refined with the Continue repo study; review-check-as-worktree-patch (technique) attached; statement unchanged
- 2026-11-17 f-b119: refined with the Abide repo study (verifier b119 missed item: narrow existence questions, not vague whole-hunk ones); statement unchanged
- 2026-11-17 b129: refined with the Elephant-Goldfish repo study; statement unchanged
- 2026-11-17 b133: refined with the eslint-plugin-boundaries repo study; statement unchanged
- 2026-11-18 b149: split-review-bots-by-focus (technique) attached from the pnpm repo study; statement unchanged
- 2026-11-18 b152: refined with the SDD template repo study; statement unchanged
- 2026-11-18 c: correctness-before-style-in-review demoted to technique correctness-before-style-in-review, attached here ('Make the correctness check an explicit step before any style judgement' is a specific ordering of named checks within scope-model-reviewer-to-narrow-checks' decision 'narrow, named checks rather than an open request'.)
- 2026-11-18 c: security-review-asks-for-proof-not-attack demoted to technique security-review-asks-for-proof-not-attack, attached here ('Some model providers refuse work they classify as security' makes it a provider workaround; naming 'the defect, the asset, the proof and the boundary' is a way to phrase a reviewer's 'narrow, named checks'.)
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/2 (sources/owner/2026-11-26-walkthrough-verification-2-checkers-and-context.md); reviewer-accepted wording (review/verification-2-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: statement shortened from the reviewer-accepted draft to meet the 250-word body cap (lint), meaning kept; recorded in review/verification-closeout-reconciliation-2026-11-26.md for review
