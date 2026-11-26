# Harness engineering/11: faithful rewordings of its governing ideas (drafts for review, 2026-11-26)
Source: sources/owner/2026-11-26-walkthrough-harness-engineering-11-handoffs-and-continuation.md (owner answer "Yes"), which replaced the mandatory full trace, the model-strength exceptions and the fixed specialist and checker setup. These drafts only implement that answer: one signed replacement and one unsigned one. Nothing is filed or applied: concepts/ and consumption/ are unchanged during the decision's review. Each statement is kept under the 40-word cap.

## share-full-traces-between-agents (signed; conflict: a full trace for every agent, with a model-strength exception)
- Current signed record: consumption/agreed.json, agreed 2026-11-18T14:49:36.111Z; also in every Atlas pull snapshot.
- Current statement: "When several agents work on one task, pass each one the full trace of earlier actions, not just a task message, except to a stronger model taking over. Earlier turns and tool calls carry decisions a copied task leaves out."
- Draft wording (40 words): "When an agent helps with or takes over existing work, give it what its role needs: relevant decisions, status, blockers and a path to the originals. A brief, summary, excerpts or full trace can serve if meaning and force survive."
- Display name: "Give a receiving agent what its role needs" (slug kept).
- Path at closeout: file with ./sb propose, publish so the page shows it, record the owner-accepted proposal decision and the idea's state (guarded by its current version), export, and pull so the statement is replaced with a History line; the old statement stays in log.jsonl, the snapshots and git history.

## agent-as-tool-or-handoff-by-turn-owner (no direct record, not yet covered by any agreed bundle; conflict: a calling mechanism fixed by who owns the turn)
- Current statement: "Call a specialist agent as a tool when it does a bounded subtask and the caller should keep the conversation; hand off when routing is the workflow and the specialist should own the rest of the turn."
- Draft wording (37 words): "Make responsibility clear when a specialist joins: it can return a bounded result while the caller stays responsible, or a successor can take ownership. Tools, messages or shared records can support either; no calling mechanism is required."
- Display name: "Make responsibility clear when a specialist joins" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## Closeout queue
- The reviewer accepted both drafts (review/codex-review/harness-engineering-11-audit-2026-11-26.md); both are queued for the theme closeout: share-full-traces-between-agents through an owner-accepted rewording proposal and pull (signed), and agent-as-tool-or-handoff-by-turn-owner through a direct statement edit with a History line (unsigned), before final bundling. Nothing is applied now.
