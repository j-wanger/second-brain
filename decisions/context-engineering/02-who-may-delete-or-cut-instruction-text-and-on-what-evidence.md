---
id: context-engineering/2
theme: context-engineering
question: Who may delete or cut instruction text, and on what evidence?
principle: Cut instruction text only with a person's approval or a behaviour check that includes hard tasks and a weaker model.
check: 'List every path that removes instruction text: hand edits, prompt optimizers, retiring capability aids, scripts that patch prompts. Met: each path requires a named person''s approval or a recorded behaviour check that includes hard tasks and a weaker model, and line reasons live in a file or comment the agent does not load. Partial: the gate holds on every path but reasons sit in agent-loaded text or are missing for some lines. Gap: any path deletes text with neither approval nor check.'
status: proposed
ideas:
- record-why-each-instruction-exists
loose:
- edit-upstream-text-only-at-exact-anchors
from:
- context-engineering/3
audit: open
---
**Default:** Cut instruction text only with a person's approval or a behaviour check that includes hard tasks and a weaker model. This covers every path that removes text: hand edits, prompt optimizers, retiring capability aids and scripts that patch prompts. Record each line's target failure and whether it recurred in notes maintainers see and the agent does not load, so the person or check deciding a cut knows what the line was for.
**Why:** A model-run deletion protocol emptied one prompt in eight and scored worse. Instruction files only grow because a line's reason is cheap to note when added and costly to rebuild later, and rules kept without a reason become too risky to delete.
**Changes when:** None known yet for the gate, which is a settled owner rule. For where reasons live: none known yet (one project states a rule's reason in the agent's own file, unmeasured).

## Open
- Checker: edit-upstream-text-only-at-exact-anchors was dropped from this decision. It is in no rewritten decision and is not marked loose. Owner rule:

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
