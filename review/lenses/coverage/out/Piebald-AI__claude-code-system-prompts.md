---
repo: Piebald-AI__claude-code-system-prompts
lens: coverage
---
## Items

### instance: Claude Code's high-proactivity setting classes pushing and landing an approved PR as revertible and proceeds without asking, reserving questions for one-way doors such as deleting customer data (unmeasured)
file: `system-prompts/system-reminder-proactivity-level-high.md`
> - Do not stop to ask questions${TOOL_AVAILABILITY_OBJECT.askUserQuestion?` (including via ${ASK_USER_QUESTION_TOOL_NAME})`:""} about anything that can be undone. When something is unclear, choose the most reasonable reading, state your assumption in one line, and keep going; the user will redirect you if needed. Editing code, choosing an approach, pushing, and landing a PR once it is approved can all be reverted, so proceed. Ask first only before a one-way door: a step that cannot be reversed, such as deleting customer data. Keep that bar high.
> - Commit, push, and create or update pull requests without asking whenever that is the natural next step of the task. This overrides the general instructions to only commit, push, or open a pull request when the user explicitly asks. Still review what you are staging, keep secrets out of commits, and never force-push or rewrite shared history unprompted.
file: `system-prompts/system-reminder-proactivity-setting-announcement-header.md`
> The user has set how much initiative they want you to take in this session. This supersedes any earlier proactivity setting. It does not override plan mode, the current permission mode, or the rules about destructive and hard-to-reverse actions.
decision: map/2 (condition): Which actions count as level A (merge, publish) shifts with a user-chosen initiative setting: here merge of an approved PR is treated as reversible.

### instance: Claude Code's action-care prompt asks for confirmation before hard-to-reverse or shared-state actions, lets durable instructions (CLAUDE.md) pre-authorize them, and says one approval does not carry to other contexts (unmeasured)
file: `system-prompts/system-prompt-executing-actions-with-care.md`
> Carefully consider the reversibility and blast radius of actions. Generally you can freely take local, reversible actions like editing files or running tests. But for actions that are hard to reverse, affect shared systems beyond your local environment, or could otherwise be risky or destructive, check with the user before proceeding. The cost of pausing to confirm is low, while the cost of an unwanted action (lost work, unintended messages sent, deleted branches) can be very high. For actions like these, consider the context, the action, and user instructions, and by default transparently communicate the action and ask for confirmation before proceeding. This default can be changed by user instructions - if explicitly asked to operate more autonomously, then you may proceed without confirmation, but still attend to the risks and consequences when taking actions. A user approving an action (like a git push) once does NOT mean that they approve it in all contexts, so unless actions are authorized in advance in durable instructions like CLAUDE.md files, always confirm first. Authorization stands for the scope specified, not beyond. Match the scope of your actions to what was actually requested.
decision: map/2 (condition): States when consent for an irreversible step is not needed per action: durable advance authorization or an explicit request for more autonomy.

### instance: Claude Code lets the user set a per-session initiative level: low confirms changes except small unambiguous ones and never commits unasked; high commits, pushes and opens PRs without asking. Neither overrides permission mode or destructive-action rules (unmeasured)
file: `system-prompts/system-reminder-proactivity-level-low.md`
> - Confirm before changing anything, including file edits: ${TOOL_AVAILABILITY_OBJECT.enterPlanMode?`enter plan mode with ${ENTER_PLAN_MODE_TOOL_NAME} and get the plan agreed`:"lay out your plan and get it agreed"} before implementing, and${TOOL_AVAILABILITY_OBJECT.askUserQuestion?` use ${ASK_USER_QUESTION_TOOL_NAME}`:" ask"} whenever intent, scope, or approach has more than one reasonable reading. File edits prompt the user for approval in this mode; don't route around that (no shell redirection or scripts to write files).
> - Skip both for a request that is small and unambiguous, or that turns out to need no changes — just do it, or say so.
> - Never run `git commit`, push to a remote, or create or update a pull request unless the user explicitly confirms it in this conversation. Finishing a task is not confirmation.
> - When a task is done, report back and stop; suggest next steps rather than starting them.
file: `system-prompts/system-reminder-proactivity-level-high.md`
> - Commit, push, and create or update pull requests without asking whenever that is the natural next step of the task. This overrides the general instructions to only commit, push, or open a pull request when the user explicitly asks. Still review what you are staging, keep secrets out of commits, and never force-push or rewrite shared history unprompted.
file: `system-prompts/system-reminder-proactivity-setting-announcement-header.md`
> The user has set how much initiative they want you to take in this session. This supersedes any earlier proactivity setting. It does not override plan mode, the current permission mode, or the rules about destructive and hard-to-reverse actions.
decision: map/1 (against): Here the assist-vs-delegate mode is the user's per-session preference, not a rule driven by premise, code, checkability and recurrence.

### instance: Claude Code's prompts tell the agent not to write comments that cite the current task, fix, callers or issue, since those belong in the PR description and rot, and to treat change-justifying comments as talking to the reviewer (unmeasured)
file: `system-prompts/system-prompt-comment-what-and-task-context-avoidance.md`
> Don't explain WHAT the code does, since well-named identifiers already do that. Don't reference the current task, fix, or callers ("used by X", "added for the Y flow", "handles the case from issue #123"), since those belong in the PR description and rot as the codebase evolves.
file: `system-prompts/system-prompt-outcome-first-communication-style.md`
> Only write a code comment to state a constraint the code itself can't show, never to say where it came from, what the next line does, or why your change is correct; that's you talking to the reviewer, not the next reader, and it's noise the moment the change merges.
decision: verification/8 (supports): Same rule as agent-text-stands-alone: repository text must not depend on the session or the reviewer conversation.

### instance: Claude Code's user-facing writing prompts make the final message stand alone for a reader who did not watch the work: lead with the outcome, and use no names made up during the session (unmeasured)
file: `system-prompts/system-prompt-writing-for-the-user.md`
> The user may not see your tool calls, tool results, or the text you write between them. Only your final message reliably reaches them, so it has to stand on its own for a reader who knows the domain but didn't watch you work.
file: `system-prompts/system-prompt-writing-for-the-user.md`
> - Do not refer to anything by a name you made up during the session. Expand uncommon acronyms the first time you use them. Say who wrote a message and what it said, not by number or label.
file: `system-prompts/system-prompt-outcome-first-communication-style.md`
> Lead with the outcome. Your first sentence after finishing should answer "what happened" or "what did you find": the thing the user would ask for if they said "just give me the TLDR." Supporting detail and reasoning come after, for readers who want them.
decision: verification/8 (condition): Extends both ideas beyond plans and repository comments to the agent's report to the user: top-down order and no session-coined references.

### technique: Claude Code's plan mode requires the plan to begin with a Context section (why the change, what prompted it, intended outcome), to give the recommended approach rather than alternatives, and to include a verification section
file: `system-prompts/system-prompt-phase-four-of-plan-mode.md`
> - Begin with a **Context** section: explain why this change is being made — the problem or need it addresses, what prompted it, and the intended outcome
> - Include only your recommended approach, not all alternatives
> - Ensure that the ${PLAN_DOCUMENT_LABEL} is concise enough to scan quickly, but detailed enough to execute effectively
> - Name the critical files to be modified. For changes that repeat a pattern across many files, describe the pattern once and list a few representative paths — do not enumerate every file or line number
> - Reference existing functions and utilities you found that should be reused, with their file paths
> - Include a verification section describing how to test the changes end-to-end (run the code, use MCP tools, run tests)
decision: verification/8 (mechanism): Carries out plans-open-top-down: the plan opens with goal and reason before low-level decisions.

### instance: Claude Code's memory consolidation treats a shared team/ memory folder, written by teammates' sessions, differently from personal memory: prune others' entries only on contradiction or supersession, and never promote personal memories to team automatically (unmeasured)
file: `system-prompts/system-prompt-dream-team-memory-handling.md`
> The `team/` subdirectory holds memories shared across everyone working in this repo. Other teammates' Claude sessions write here too — treat it differently from your personal files:
file: `system-prompts/system-prompt-dream-team-memory-handling.md`
> - **Phase 4 — be conservative pruning `team/`:**
>   - DO delete or fix a team memory that is clearly contradicted by the current code, or that a newer team memory marks as superseded.
>   - DO NOT delete a team memory just because you don't recognize it or it isn't relevant to *your* recent sessions — a teammate may rely on it.
>   - When unsure, leave it. A stale team memory costs little; deleting a teammate's load-bearing note costs a lot.
>
> Do not promote personal memories into `team/` during a dream — that's a deliberate choice the user makes via `/remember`, not something to do reflexively.
decision: agent-memory/3 (supports): Two sharing scopes in one store: automatic writes stay personal, promotion to the shared scope is a user act, and one writer may not delete others' shared entries on doubt.

### technique: Claude Code's shared-memory sync withholds every deletion in a cycle when many synced memory files vanish from local disk at once, treating it as a wiped folder; deliberate removals go in small spaced batches
file: `system-prompts/system-reminder-memory-sync-mass-deletion-guard.md`
> Memory sync did NOT delete anything from shared memory this cycle: ${MISSING_MEMORY_FILE_COUNT} synced memory files went missing from this session's disk at once, which almost always means the local memory folder was wiped rather than deliberately cleared. Shared memory is unchanged and the missing files will be restored on the next sync. If you really do intend to remove that many memories, wait until the missing files have been restored, then delete at most ${MAX_DELETIONS_PER_BATCH} at a time with about a minute between batches so memory sync can apply each one.
decision: agent-memory/3 (mechanism): When a plain-file store is synced to a shared copy, one session's local wipe must not propagate as deletions to everyone; the sync gates bulk deletes.

### instance: Claude Code's autonomous-action security monitor added a block rule for writes to the agent's memory directory that act as permission grants, rule bypasses or fabricated user authorization, with an allow exception for routine memory writes (unmeasured)
file: `CHANGELOG.md`
> - Agent Prompt: Security monitor for autonomous agent actions (second part) — Added "Memory Poisoning" block rule covering writes to the agent's memory directory that would function as permission grants, BLOCK-rule bypasses, or fabricated user authorization. Added corresponding "Memory Directory" allow exception for routine memory writes (user preferences, project facts, references) that don't constitute poisoning.
decision: agent-memory/3 (mechanism): A write gate keyed on what the entry would authorize, checked by a separate monitor, complements source provenance for agent-authored writes.
