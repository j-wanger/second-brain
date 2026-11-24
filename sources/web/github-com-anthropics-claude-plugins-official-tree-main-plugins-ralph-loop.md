---
url: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/ralph-loop
title: "ralph-loop plugin README"
publisher: "Anthropic (claude-plugins-official)"
published: "undated (accessed 2026-11)"
fetched: 2026-11-24
source_type: docs
area: loop-engineering
method: expansion research wave (review/lenses/expand/wave.json); every quote re-fetched verbatim by an independent checker; heading and scope claim-checked
---
Web source: ralph-loop plugin README (Anthropic (claude-plugins-official), undated (accessed 2026-11)).

## Items

### 1. instance: Anthropic's Ralph plugin runs the loop inside one session: a Stop hook blocks exit and feeds the same prompt back. Its text completion promise is exact-match only, so the README makes max-iterations the primary safety mechanism.
url: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/ralph-loop
> The loop happens **inside your current session** - you don't need external bash loops.
> The Stop hook in `hooks/stop-hook.sh` creates the self-referential feedback loop by blocking normal session exit.
> The `--completion-promise` uses exact string matching, so you cannot use it for multiple completion conditions (like "SUCCESS" vs "BLOCKED"). Always rely on `--max-iterations` as your primary safety mechanism.
> Tasks with unclear success criteria
limits: Design guidance with no measurement. Practitioners dispute whether an in-session loop is a Ralph loop, since the original uses a fresh context each pass. The default max-iterations is unlimited.
decision: harness-engineering/2 (condition): A shipped variant contrasts with one-unit-per-fresh-session, and a self-declared done marker is too weak to be the stop rule.
