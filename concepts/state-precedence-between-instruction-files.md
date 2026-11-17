---
name: Instruction files loaded together need a stated precedence
aliases: [stacked instruction files, instruction conflicts, file precedence]
kind: principle
parent: null
hubs:
  - {hub: stale-or-conflicting-facts, role: primary}
relations:
  - {to: memory-fit-for-use, type: overlaps, why: "both choose among stored guidance that disagrees; this covers instruction files loaded at once, with the winner fixed by a stated rank instead of by fitness for the query"}
---
When several instruction files load into one context, state which wins on a conflict. Files concatenated with no stated precedence leave the agent to pick either rule arbitrarily.

## Implementations
- notes/items/docs-claude-com-en-docs-claude-code-memory.md: instruction files from several levels are concatenated without resolving conflicts, and the docs say the agent may pick one arbitrarily; an audit command looks for contradictory instructions (vendor statement, unmeasured; the case to avoid)
- notes/items/gh-openclaw-openclaw.md: bootstrap files are sorted by a fixed rank map, each with a one-line role statement saying what overrides it (unmeasured)
- notes/items/chromium-googlesource-com-chromiumos-repohooks-refs-heads-main-blocked-terms-txt.md: per-directory override files resolve by nearest up the tree; the nearest file replaces the others and nothing merges

## History
- 2026-11-16 f-b31: created (verifier b31, logs 4039 and 4165): the b31 store_gap said no idea covers conflicting instructions; the Claude Code memory line moved here from memory-fit-for-use and the OpenClaw rank-order entry from content-keeps-its-trust-tier
- 2026-11-16 b43: refined with ChromiumOS repohooks; statement unchanged
- notes/items/gh-anthropics-claude-code-issues-89733.md: a rule findable in context is not one obeyed, and a compaction summary saying a past agreement can outrank the live rule (a commenter's warning, unmeasured)

## History
- 2026-11-16 f-b31: created (verifier b31, logs 4039 and 4165): the b31 store_gap said no idea covers conflicting instructions; the Claude Code memory line moved here from memory-fit-for-use and the OpenClaw rank-order entry from content-keeps-its-trust-tier
- 2026-11-16 b44: refined with Claude Code issue 89733; statement unchanged
