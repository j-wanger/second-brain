---
name: A durable run record writes pointers and bounded excerpts, not copies
aliases: [bounded session log, pointer over snapshot, excerpt plus pointer]
kind: principle
parent: null
theme: agent-memory
hubs:
  - {hub: context-budget, role: primary}
relations:
  - {to: derived-knowledge-checkable-against-origin, type: borrows_from, why: "a superseding record points back to the earlier one instead of restating it"}
  - {to: limits-outside-the-agent, type: supports, why: "a size or growth bound on what a run writes is one limit held outside the agent"}
---
A durable record of agent runs, such as a session log, stores pointers to what it supersedes and bounded excerpts of tool output, never repeated snapshots or raw output. Otherwise it grows without limit; compression cuts disk, not writes.

## Implementations
- notes/items/gh-openai-codex-issues-24948.md: a coding-agent session log copied the retained history into every compaction record and kept raw tool output, reaching hundreds of MB to tens of GB per file (the case to avoid)
- notes/items/gh-openai-codex-issues-24948.md: compression as the fix cuts disk, not writes, and needed locks, materialization and dual-file recovery (unmeasured)
- sources/repos/Infini-AI-Lab__hermit.md: Hermit's learner journal keeps only its last five entries in full, older ones collapsing to a digest line, while open investigations sit in a separate docket that never rolls (unmeasured)
- sources/repos/KenSuh__open-agent-harness.md: the project wiki's log never grows without limit: above 512,000 bytes the oldest whole entries move to numbered archive files, and lint only lists candidates, never deleting (unmeasured)
- sources/repos/langchain-ai__deepagents.md: binary blocks are written once to a blob store keyed by SHA-256 and replaced in checkpointed state by a reference, rehydrated for model requests; a missing blob tells the model to re-read the file (unmeasured)
- sources/repos/langchain-ai__langgraph.md: append-only channels such as message history checkpoint a sentinel and rebuild state by replaying writes, with a full snapshot every 100 updates or 5000 supersteps to bound replay (unmeasured)
- sources/repos/pi-pod__pipod.md: durable prompt events keep only image descriptors (MIME type, size), not pixels (unmeasured)
- sources/repos/temporalio__sdk-python.md: continue-as-new drops dedup state of publishers idle past a TTL

## History
- 2026-11-16 b38: created from the Codex session-log growth issue; no idea covered how big a durable agent record may grow
- 2026-11-16 b40: records-outside-source-keyed-by-commit (technique) attached from public-inbox; statement unchanged
- 2026-11-16 f-b52: refined with the CockroachDB agent-pipeline post, moved from records-outside-source-keyed-by-commit (verifier b52, log 7924); statement unchanged
- 2026-11-16 f-fix-b55: CockroachDB archive-branch line removed (verifier fix-b55, log 8979): an archive branch holding full transcripts so diffs stay code-only shares the topic, not this statement; statement unchanged
- 2026-11-16 b64: sidecar-record-keyed-by-own-hash (technique) attached from the datalad run manual; statement unchanged
- 2026-11-16 b64: no-change-no-record (technique) attached from the datalad run manual; statement unchanged
- 2026-11-17 f-b66: refined with Machinist (verifier b66, log 10190; verifier m-b63, log 10409 and missed item): process records moved from public forge comments to a private local store, re-placed here after the merge repair removed the claim from records-outside-source-keyed-by-commit; statement unchanged
- 2026-11-17 f-fix-b67: Machinist line removed (verifier fix-b67, logs 10993 and 11015): moving a journal to a private store says nothing about pointers or bounded excerpts; re-placed as a project applies line; statement unchanged
- 2026-11-17 b81: output-folder-byte-cap (technique) attached from microsoft/playwright-cli; statement unchanged
- 2026-11-17 b95: prune-index-and-expire-worktrees (technique) attached from the git-context-controller repo study; statement unchanged
- 2026-11-17 b96: refined with the Hermit repo; statement unchanged
- 2026-11-17 b97: bounded-load-reopened-huge-session (evidence+) attached from ccpocket; statement unchanged
- 2026-11-17 b97: refined with open-agent-harness; statement unchanged
- 2026-11-17 b101: tool-output-dominates-event-storage (evidence+) attached from the OpenHands software agent SDK; statement unchanged
- 2026-11-18 b137: refined with the deepagents repo study; statement unchanged
- 2026-11-18 b137: refined with the langgraph repo study; statement unchanged
- 2026-11-18 b149: refined with the pi pod repo study; statement unchanged
- 2026-11-18 b158: Temporal workflow-streams TTL line added; statement unchanged
