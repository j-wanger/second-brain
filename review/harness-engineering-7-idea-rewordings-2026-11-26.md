# Harness engineering/7: faithful rewordings of its governing ideas (drafts for review, 2026-11-26)
Source: sources/owner/2026-11-26-walkthrough-harness-engineering-7-delegation-and-writing.md (owner answer "Yes"), which replaced the fixed list of acceptable delegation types, the blanket single-writer rule and the blanket rejection of delegation on small tasks. These drafts only implement that answer (the single-writer-agents wording follows the reviewer's correction): one signed replacement and two unsigned ones. Nothing is filed or applied: concepts/ and consumption/ are unchanged during the decision's review. Each statement is kept under the 40-word cap.

## single-writer-agents (signed; conflict: only one agent may ever change the work)
- Current signed record: consumption/agreed.json, agreed 2026-11-16T21:08:47.008Z; also in every Atlas pull snapshot.
- Current statement: "When several agents work on one task, only one of them changes the work. Each action carries unstated choices, so parallel writers conflict; other agents contribute review, answers or gathered results."
- Draft wording (37 words): "When several agents work on one task, make responsibility for each change explicit: one active writer per shared part is a useful default, while others inform it. Concurrent changes need coordination preventing unintended overwrites and stale acceptance."
- Display name: "Make responsibility for each change explicit" (slug kept).
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version), export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## fan-out-only-for-separable-work (no direct record, not yet covered by any agreed bundle; conflict: a fixed list of kinds and a blanket small-task rejection)
- Current statement: "A sub-agent pays only when the work separates: large reads the caller does not need, complementary parts with clear owners, alternative attempts with selection, independent checking, or measured tool confusion. On small bounded tasks fan-out raises cost and lowers success."
- Draft wording (36 words): "Delegate to another agent when it makes a concrete contribution worth its coordination cost, such as separate evidence, a different hypothesis, a separable part, an alternative candidate or independent review. Task size alone does not decide."
- Display name: "Delegate for a concrete contribution worth its cost" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## same-model-swarms-fail-together (no direct record, not yet covered by any agreed bundle; narrow conflict: implies changing the model gives independence)
- Current statement: "Many copies of one model acting together fail in correlated ways: they make the same choices, flood shared resources and collude, and coordination does not emerge from individual capability. Prompted roles or hierarchy mostly change this little; the model does."
- Draft wording (36 words): "Agents sharing a model, prompts, context or tests can fail in correlated ways: the same choices, shared-resource floods, collusion. Agreement is not independent evidence by itself, and different models or role prompts do not guarantee independence."
- Display name: "Shared models, prompts or context can make agents fail together" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## Closeout queue
- The reviewer accepted all three drafts as faithful (review/codex-review/harness-engineering-7-audit-2026-11-26.md); all three are queued for the theme closeout: single-writer-agents through an owner-accepted rewording proposal and pull (signed), and fan-out-only-for-separable-work and same-model-swarms-fail-together through direct statement edits with History lines (unsigned), before final bundling. Nothing is applied now.
