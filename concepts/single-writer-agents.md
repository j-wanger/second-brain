---
name: Make responsibility for each change explicit
aliases: [single-threaded writes, intelligence not actions, no parallel writers]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: deliver-messages-when-agent-idle, type: overlaps, why: "shared: several agents working at once must not disrupt each other's work; differs: this one makes responsibility for each change explicit, that one times messages by what they change"}
  - {to: share-full-traces-between-agents, type: overlaps, why: "both answer conflicting unstated choices between agents on one task; this one makes responsibility for each change explicit, that one carries what the receiving role needs"}
  - {to: independent-verifier, type: supports, why: "a reviewer adds findings, or a proposed patch in its own permitted area, while independent acceptance of the result is kept"}
  - {to: parallel-tasks-collide-in-shared-files, type: overlaps, why: "shared: parallel writers conflict; differs: that one is separate tasks on one repository, this one several agents on one task"}
  - {to: concurrent-agents-conflict-through-reads, type: overlaps, why: "shared: concurrent writers break each other's assumptions; differs: this one makes responsibility for each change explicit, that one tracks what each writer read"}
  - {to: shared-work-view-carries-coordination, type: overlaps, why: "shared: parallel writers on one task fail to integrate; differs: this one makes responsibility for each change explicit, that one gives writers a current view of each other's work"}
---
When several agents work on one task, make responsibility for each change explicit: one active writer per shared part is a useful default, while others inform it. Concurrent changes need coordination preventing unintended overwrites and stale acceptance.

## Implementations
- bound: notes/items/anthropic-com-engineering-building-c-compiler.md: 16 parallel writers with lock files and standing roles (dedupe, speed, design critique, docs) built a compiler, yet on one shared bug they overwrote each other (unmeasured)
- bound: notes/items/cursor-com-blog-self-driving-codebases.md: the final design ran hundreds of workers, each changing code in its own repo copy blind to the wider system and handing results to a planner; the central merge gate was cut and a small steady error rate accepted (vendor post, unmeasured)
- notes/items/gh-automazeio-ccpm.md: CCPM runs one subagent per stream in one shared worktree, kept apart only by prose file assignments, so conflict safety rests on obedience (the case to avoid, unmeasured)
- sources/repos/gastownhall__gastown.md: a worker that exits without closing its task gets the task reopened and re-dispatched by a patrol; the template reports 6-7 workers on one task (the case to avoid, unmeasured)
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: two subagents splitting a game build made mismatched style choices even with the task copied to each (a toy example, unmeasured)
- notes/items/arxiv-org-abs-2601-13295.md: CooperBench gives two peer agents compatible features on overlapping code and compares them with one solo agent doing both; the second agent cost more than it added
- notes/items/gh-championswimmer-pi-subagent-manager.md: a proposed tester session beside the builder, read-and-run only, whose messages reach the builder mid-run or between turns (unmeasured)
- notes/items/mariozechner-at-posts-2025-11-30-pi-coding-agent.md: sub-agents endorsed only for code review; parallel sub-agents building features called an anti-pattern (one person's experience, unmeasured)
- +17 more like these: notes/items/cognition-ai-blog-dont-build-multi-agents.md; notes/items/eachlabs-ai-blog-we-timed-our-coding-agents-92-of-the-work-happened-before-code-.md; notes/items/gh-pre-commit-pre-commit.md; notes/items/news-ycombinator-com-item-id-50366117.md; notes/items/cognition-com-blog-multi-agents-working.md; notes/items/gh-langchain-ai-langgraph.md; notes/items/code-claude-com-docs-en-agent-teams.md; notes/items/arxiv-org-abs-2607-21656.md; sources/repos/EveryInc__compound-engineering-plugin.md; sources/repos/Fission-AI__OpenSpec.md; sources/repos/KaituoZhang__AsynCodeBench.md; sources/repos/OrchestratorInc__agent-orchestrator.md; sources/repos/OthmanAdi__planning-with-files.md; sources/repos/Piebald-AI__claude-code-system-prompts.md; sources/repos/google-gemini__gemini-cli.md; sources/repos/trufflesecurity__trufflehog.md
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: a big model describing edits for a small model to apply was fragile, since small ambiguities produced wrong edits; one model now decides and edits in one action (unmeasured)
- notes/items/eachlabs-ai-blog-we-timed-our-coding-agents-92-of-the-work-happened-before-code-.md: one writer behind a task lock, read-only exploration in parallel, a separate per-step verifier (unmeasured)
- notes/items/gh-pre-commit-pre-commit.md: stash-and-restore drops a fixer's conflicting edits (avoid)
- notes/items/news-ycombinator-com-item-id-50366117.md: an orchestrator runs planner, coder and reviewer, possibly on different vendors; the reviewer is read-only and each scope starts the coder fresh (unmeasured)
- notes/items/cognition-com-blog-multi-agents-working.md: Cognition's 2026 follow-up keeps writes single-threaded; extra agents add judgment, such as review and advice, not actions (unmeasured)
- notes/items/gh-langchain-ai-langgraph.md: LangGraph applies a step's writes together after all tasks finish, and two tasks writing one single-value key in a step raise an error unless a reducer is declared to merge them (unmeasured)
- notes/items/code-claude-com-docs-en-agent-teams.md: teammates self-claim the next unblocked task from a shared list with dependencies under a file lock; dependents unblock when a task completes
- notes/items/arxiv-org-abs-2607-21656.md: reviewers return findings and a verdict and the builder makes the fix, since the measured harm came from a reviewer forced to replace the code (unmeasured for findings-only review)
- sources/repos/EveryInc__compound-engineering-plugin.md: only the orchestrator writes product files; first-phase subagents write to per-run scratch only and never touch tracked paths (unmeasured)
- sources/repos/Fission-AI__OpenSpec.md: after implementation three independent reviewers run in parallel and none edits; only then a serial simplify pass edits, since it changes the working tree (unmeasured)
- sources/repos/KaituoZhang__AsynCodeBench.md: the online manager never writes to the integrated repository or worker worktrees; it edits a private worktree and the harness validates, commits and fast-forwards each patch (unmeasured)
- sources/repos/OrchestratorInc__agent-orchestrator.md: switching a session between controllers freezes input, drains to a turn boundary, records a checkpoint, closes the source before attaching the target, and verifies replay reaches the checkpoint (unmeasured)
- sources/repos/OrchestratorInc__agent-orchestrator.md: a chat front-end agent relays to the project's one live orchestrator and never starts workers itself, since the orchestrator has more context (unmeasured)
- sources/repos/OthmanAdi__planning-with-files.md: the plan file is user-owned and agents never edit it; sub-agent returns go to a progress log, and the stop gate never runs commands written in the plan (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a coordinator runs read-only research workers in parallel freely but write-heavy implementation one at a time per set of files (unmeasured)
- sources/repos/google-gemini__gemini-cli.md: a repo bot's memory file (task ledger, hypothesis ledger, decision log) is read by workers but written only by the orchestrator (unmeasured)
- sources/repos/trufflesecurity__trufflehog.md: a dependency-update skill fans sub-agents out for advisory research and diff review but keeps go.mod and go.sum edits in one coordinating agent (unmeasured)

## History
- 2026-11-16 b9: created from Cognition's multi-agent posts; no idea covered agents splitting one task; closest hub missing-information (each writer acts on a guess at the others' unstated choices); clean-context-reviewer-reports attached to independent-verifier
- 2026-11-16 f-b9: trace-sharing line and clean-context bound moved to the new idea share-full-traces-between-agents (verifier b9: the statement says nothing about trace sharing, and the bound opposes trace sharing, not a single writer); overlaps relation added; statement unchanged
- 2026-11-16 b11: refined with The Test Suite Was the Incident; statement unchanged
- 2026-11-16 f-b11: The Test Suite Was the Incident line removed (verifier b11: sessions on different features touching shared seed data is ownership across tasks, not several agents writing one task); statement unchanged
- 2026-11-16 b13: unchecked-parallel-agents-amplify-errors (evidence+) attached from the agent-scaling study; statement unchanged
- 2026-11-16 b13: refined with CooperBench; peer-agents-score-below-solo, coordination-talk-fixes-where-not-what and coordination-failure-causes attached; statement unchanged
- 2026-11-16 b13: loops-over-parallelize-serial-work (evidence+) attached from LoopsBench; statement unchanged
- 2026-11-16 b14: refined with pi-subagent-manager; statement unchanged
- 2026-11-16 b21: refined with container-use; statement unchanged
- 2026-11-16 b22: refined with a personal chat-agent repo; statement unchanged
- 2026-11-16 f-b21: container-use line removed (verifier b21: it isolates parallel writers in separate containers and branches for a human to merge, not one writer per task); statement unchanged
- 2026-11-16 f-b22: NanoClaw line removed (verifier b22, log 2772: a host-agent mailbox is one agent passing messages, not several agents on one task); statement unchanged
- 2026-11-16 b32: bounded with the C compiler post; claim-task-by-lock-commit (technique) attached; statement unchanged
- 2026-11-16 b33: overlaps relation to parallel-tasks-collide-in-shared-files added; statement unchanged
- 2026-11-16 f-b34: bounded with the self-driving codebases post's final design (verifier b34, log 4613 and its missed item: hundreds of parallel workers changing code is a plain limit the batch never recorded); shared-lock-file-stalled-agents detached; statement unchanged
- 2026-11-16 b39: refined with the pi post; statement unchanged
- 2026-11-16 b43: evidence attached from the dynamic-concurrency study; statement unchanged
- 2026-11-16 b44: refined with the each::labs agent-timing post; statement unchanged
- 2026-11-16 b46: refined with pre-commit; statement unchanged
- 2026-11-16 b48: refined with the HN agentic-setup thread (neal); statement unchanged
- 2026-11-16 f-b46: pre-commit line removed (verifier b46, log 6750): a fixer and a person's unstaged changes are not agents, and a restore silently discarding edits is not several agents' choices conflicting; statement unchanged
- 2026-11-16 b52: refined with Cognition's multi-agents-working post; statement unchanged
- 2026-11-16 f-b47: overlaps relation to deliver-messages-when-agent-idle mirrored (verifier b47, log 6989); statement unchanged
- 2026-11-17 b68: refined with LangGraph; statement unchanged
- 2026-11-17 b73: refined with the CCPM repo study; statement unchanged
- 2026-11-17 b75: overlaps relation to concurrent-agents-conflict-through-reads added; statement unchanged
- 2026-11-17 f-b72: verifier b72 (log 11110): agent-teams lock-guarded self-claim line moved here from fan-out-only-for-separable-work; statement unchanged
- 2026-11-17 b84: refined with the cross-model code review paper; rewriting-reviewer-never-kept-draft (evidence+) attached; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the compound-engineering plugin repo study
- 2026-11-17 b93: refined, Implementations line from the OpenSpec repo study
- 2026-11-17 b97: refined with AsynCodeBench; statement unchanged
- 2026-11-17 b101: refined with the agent-orchestrator handoff research; statement unchanged
- 2026-11-17 b101: refined with the agent-orchestrator relay rules; statement unchanged
- 2026-11-17 b101: refined with the planning-with-files agent rules; statement unchanged
- 2026-11-17 f-b102: refined with the claude-code-system-prompts coordinator prompt (verifier b102, missed item at log 14654); signed-off statement unchanged
- 2026-11-17 b115: refined with the CCPM repo study; statement unchanged
- 2026-11-17 b120: lead-prompt-integration-hard-rule (technique) attached from the CooperBench repo study; statement unchanged
- 2026-11-17 b120: overlaps relation to the new idea shared-work-view-carries-coordination; statement unchanged
- 2026-11-17 f-b115: CCPM repo prose file-assignment line removed (verifier b115: the gh-automazeio-ccpm note line already records it as the case to avoid); statement unchanged
- 2026-11-17 b127: refined; Implementations line from the Gas Town repo study; statement unchanged
- 2026-11-17 b127: exclusive-merge-slot (technique) attached from the beads repo study; statement unchanged
- 2026-11-17 b129: refined with the Gemini CLI repo study; statement unchanged
- 2026-11-17 b129: refined with the Elephant-Goldfish repo study; statement unchanged
- 2026-11-17 f-b129: Elephant-Goldfish line moved to fan-out-only-for-separable-work (verifier b129, log 17907): its workers are several parallel writers kept apart by partitioning, not one writer
- 2026-11-18 b146: refined with the OpenAI Agents SDK repo study; statement unchanged
- 2026-11-18 f-b146: openai__openai-agents-python line removed (verifier b146, log 19663): the rule is two persistence mechanisms owning one history, not several agents on one task
- 2026-11-18 b160: Implementations line from the trufflehog repo study; statement unchanged
- 2026-11-18 f-assess: subagent-gains-only-on-longest-tasks and parallel-writers-built-a-compiler (evidence-) attached (assessment item 6): parallel writers paid off on the longest tasks and on split work; statement unchanged, rewording proposed
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to deliver-messages-when-agent-idle); relation why (to share-full-traces-between-agents); relation why (to independent-verifier); relation why (to concurrent-agents-conflict-through-reads); relation why (to shared-work-view-carries-coordination)
- 2026-11-26 p: owner accepted proposal single-writer-agents@he-walkthrough-2026-11-26; statement replaced
- 2026-11-26 harness-engineering closeout: name replaced with the reviewer-accepted display name (review/harness-engineering-7-idea-rewordings-2026-11-26.md) after the signed rewording was accepted and pulled (33b07141)
