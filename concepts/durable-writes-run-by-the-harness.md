---
cap_exempt: "2026-11-18 set on main: other sources' lines restored verbatim (verifier m-b135) cannot fit the cap"
name: Required writes are ensured and verified by the workflow
aliases: [memory write as a tool call, harness-run save]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: memory-recall-misses, role: primary}
relations:
  - {to: deterministic-baseline-first, type: borrows_from, why: "the workflow chooses code or a model by what each step needs; here the step is ensuring a required write completes and is verified"}
---
The workflow ensures required authorized writes complete or remain visibly pending or failed, checking the actual destination and result. Models may draft content or invoke write tools; optional model recall alone cannot ensure persistence.

## Implementations

- sources/repos/github__spec-kit.md: Spec Kit's mandatory extension hooks run only if the agent follows prompt text, so the prompt must say that emitting the hook block does not run it (the case to avoid, unmeasured)
- sources/repos/letta-ai__letta-code.md: the harness, not the reflection agent, merges its memory worktree; a transcript counts as consumed only once memory lands on main (unmeasured)
- sources/repos/reticlehq__reticle.md: repo study: an agent passed on the user's request only when it remembered, so a prompt-submit hook hands over each prompt (unmeasured)
- sources/repos/langchain-ai__open-swe.md: a completion hook replies for any run ending in error or timeout, so the answer does not depend on the agent remembering (unmeasured)
- notes/items/forum-cursor-com-t-are-my-memories-gone-144057.md: the agent saved memories through a model tool call; the note infers any kept write path should be a command the orchestrator runs (inferred, unmeasured)
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: supervisor learning rows are written by the server on tool dispatch, a side channel that never changes the tool's result; a shadow mode emits metrics only (unmeasured)
- sources/repos/VirtusLab__orca.md: Orca's flow, not the agent, commits, branches, pushes and opens PRs; agents are told to leave edits uncommitted, and review by another agent is required in code (unmeasured)
- sources/repos/affaan-m__ECC.md: learning observation moved from a skill to hooks, since the authors say skills fire about 50-80% of the time on the model's judgment and hooks always fire (unmeasured)
- +3 more like these: sources/repos/OpenHands__extensions.md; sources/repos/microsoft__playwright-mcp.md; sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md
- sources/repos/OpenHands__extensions.md: when the agent conversation ends, the wrapper commits leftover changes and opens the PR if the agent did not; no commits posts the answer as an ambiguity report (unmeasured)
- sources/repos/microsoft__playwright-mcp.md: when the triage agent ends without its required issue comment, the publish job posts one naming why: setup failed, session failed or ran out of budget, or ended silently (unmeasured)
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: two shipped bugs came from one skill calling another through prose with no shared helper, artifact or verifier, so the call silently did nothing; each integration now needs an activation predicate, a helper and an artifact (unmeasured)

## History
- 2026-11-17 f-b64: created (verifier b64, log 9938): b64's store_gap said no idea states that durable writes should be harness-run commands rather than model tool calls, which makes the outcome new; memory-write-tool-went-missing moved here from deterministic-baseline-first
- 2026-11-17 b92: refined with the mcp_agent_mail_rust repo study; statement unchanged
- 2026-11-17 b101: refined with the OpenHands issue-to-PR skill; statement unchanged
- 2026-11-17 b102: refined with the Claude Code system-prompts archive; statement unchanged
- 2026-11-17 f-b102: claude-code-system-prompts line removed: it bounds what a background extractor reads; it does not move a persistent write from a model tool call to the harness (verifier b102, log 14641); statement unchanged
- 2026-11-17 b108: Implementations line from the Orca repo
- 2026-11-17 b110: refined with the ECC repo study; statement unchanged
- 2026-11-17 b128: refined with the Spec Kit repo study; statement unchanged
- 2026-11-18 b137: refined with the open-swe repo study; statement unchanged
- 2026-11-18 b138: Implementations line from the Letta Code repo study; statement unchanged
- 2026-11-18 m-b135: trimmed after merging parallel lanes; same-round Letta Code and open-swe lines shortened for the 250-word cap; statement unchanged
- 2026-11-18 b142: refined with the playwright-mcp repo study; statement unchanged
- 2026-11-18 b152: refined with the Reticle repo study; statement unchanged
- 2026-11-18 b163: refined with a second ARIS repo study; statement unchanged
- 2026-11-18 f-m-b135: Letta Code and open-swe lines restored to their lane wording (verifier m-b135, logs 19057 and 19058): the merge repair had cut claims to fit the cap; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 harness-engineering closeout: statement replaced per the owner's walkthrough answer on harness-engineering/1 (sources/owner/2026-11-26-walkthrough-harness-engineering-1-code-and-model.md); reviewer-accepted wording (review/harness-engineering-1-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to deterministic-baseline-first)
- 2026-11-26 harness-engineering closeout: name replaced with the reviewer-accepted display name (review/harness-engineering-1-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
