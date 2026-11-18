---
cap_exempt: "2026-11-18 set on main: other sources' lines restored verbatim (verifier m-b135) cannot fit the cap"
name: Inject standing context outside history, or re-render it at each loss point
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Inject standing context at the model-call boundary, outside stored history, rendered once per session and cached, so it reapplies byte-stable after retries and compaction. If stored in history, re-render it at session start, after compaction and at sub-agent start.

## Sources

- sources/repos/langchain-ai__open-swe.md: context blocks summarized away count as unseen and are reintroduced; unmeasured
- sources/repos/aerovato__operator-memory.md: .operator-shared/specs/reference/implementation.md; transform pathway for OpenCode and Pi, persisted pathway for Codex (unmeasured)
- sources/repos/langchain-ai__deepagents.md: goal_tools.py rewrites the goal notice once it falls below the summarization cutoff; unmeasured
- sources/repos/aerovato__operator-memory.md: packages/codex/src/hook.ts re-injects on startup, clear and compact, not resume or fork whose history holds it, and blocks the session when rendering fails or is empty
- sources/repos/enes-alatas__spool.md: internal/loop/prompt.go StandingInstructionsPreamble; a resumed session whose rendered prompt hash changed gets a system note carrying the changeable sections whole, overriding the old prompt where they disagree
- sources/repos/kirodotdev__KiroCrew.md: after a backend compaction a one-shot flag re-adds skills index, preferences, learned corrections and a ledger snapshot under trusted headers with forged markers scrubbed; a turn that does not land re-arms the flag
## History
- 2026-11-17 b110: created from the operator-memory repo study
- 2026-11-17 f-b123: spool Sources line added, moved from standing-change-note-on-resume (verifier b123, log 17133: the remedy re-renders standing context into the running session, not stopping for relaunch)
- 2026-11-18 b135: Sources line from the KiroCrew repo study; statement unchanged
- 2026-11-18 b137: Sources line from the deepagents repo study
- 2026-11-18 b137: Sources line from the open-swe repo study
- 2026-11-18 m-b135: trimmed after merging parallel lanes; same-round KiroCrew, deepagents and open-swe Sources lines shortened for the 150-word cap
- 2026-11-18 f-m-b135: KiroCrew, deepagents and open-swe Sources lines restored to their lane wording (verifier m-b135, logs 19053-19055): the merge repair had shortened other lanes' lines to fit the cap
