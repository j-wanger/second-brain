---
id: context-engineering/1
theme: context-engineering
question: What does the agent get on every turn, and what does it fetch on request?
principle: Load every turn only instructions, which instruction source wins, pointers to the rest and, under a step or spend cap, used-against-cap; the agent fetches everything else through tools, except memory delivered for the type of work and role under the memory recall decision.
check: 'Capture the context of a fresh turn before any tool call and of one later cycle in a capped run, plus the tool list, and count the fresh turn''s tokens. Met: the total is below an effective-length figure measured on the product''s own workload; the loaded text holds only instructions, a sentence naming which instruction source wins, pointers (path or slug lists count), every item on a written must-hold list inline, memory delivered for the work and role under [decision: "How does memory enter the agent''s context, and through what search?"], and in the capped cycle a used-of-cap count after the cached prefix; a tool returns time left or resource use on request; no status reminder fires on a timer and no context-window standing is pushed. Partial: content is limited to those kinds but no effective length was measured, no must-hold list exists, or the precedence sentence, budget line or status tool is missing. Gap: reference documents or memory entries are injected in full every turn with no cap, the agent is never told its cap, or status is pushed by timed reminders.'
status: proposed
ideas:
- keep-loaded-context-small
- knowledge-moves-between-layers
- measure-effective-context-length
- state-precedence-between-instruction-files
- pull-status-not-pushed-nudges
- state-budget-standing-each-cycle
loose: []
from:
- context-engineering/1
- context-engineering/2
audit: open
---
**Default:** Load every turn only instructions, which instruction source wins, pointers to the rest and, under a step or spend cap, used-against-cap; the agent fetches everything else through tools, except memory delivered for the type of work and role under [decision: "How does memory enter the agent's context, and through what search?"], which governs its timing and selection. Keep a written list of must-hold rules and load each of them inline, never behind a pointer, and keep the loaded total below the effective context length measured on your own workload. State the budget line as counts used of the cap (steps, tool calls, fixes or spend), appended after the cached prefix described in [decision: "How does the running context change as a session goes on, fills up or fixates?"]; never push standing against the context window, and serve time left and hardware use through a status tool, not timed reminders. The budget line only informs: the cap is enforced under [decision: "Where do the agent's restraints, budget, stop switch and authority ceiling live?"], what persists across sessions, and the memory design behind it, follows [decision: "What must memory enable across sessions or projects, and what is the simplest design that meets those needs?"], and any memory-derived per-turn line follows [decision: "How does memory enter the agent's context, and through what search?"].
**Why:** Every-turn content is paid on each turn and its errors spread to everything the agent does, while a rule file the agent had to open itself was almost never opened and one sentence saying the code wins moved most stale-doc choices to the code. A per-iteration tool-call budget block matched baseline accuracy at a tenth of the budget, whereas reminders pushed at fixed shares of the budget hurt against a pulled status tool and a model shown its context-window standing wrapped up early.
**Changes when:** A task fails because an item behind a pointer was never opened: move that item inline. Runs stop with budget left and work unfinished once the budget line appears (one harness removed 70%/90% warnings for this, unmeasured): replace the per-cycle line with one late notice.

## Open
- Cross-reference changed 2026-11-26 for the reframed agent-memory/1 (sources/owner/2026-11-26-walkthrough-agent-memory-1-purpose-and-design.md): raw-history loading is no longer deferred there, and the earlier audit does not cover the changed precedence text. Re-audit of that change pending (audit open); owner adoption of this decision's policy is still pending.
- Memory exception changed 2026-11-26 for the owner-approved agent-memory/6 (sources/owner/2026-11-26-walkthrough-agent-memory-6-role-based-recall.md): role- and task-appropriate memory delivery is no longer excluded by the every-turn content rule (principle, Default and check); the rest of this decision is unchanged, unadopted and audit open.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
- 2026-11-26: cross-reference updated for the reframed agent-memory/1 (owner walkthrough): that decision no longer governs loading raw session history into a turn; no other change to this decision.
- 2026-11-26: audit passes -> open for the cross-reference change only.
- 2026-11-26: memory exception added for the revised agent-memory/6 in principle, Default and check; nothing else changed; audit stays open.
