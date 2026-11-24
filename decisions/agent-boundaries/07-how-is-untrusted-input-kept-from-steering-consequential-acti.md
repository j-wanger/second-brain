---
id: agent-boundaries/7
theme: agent-boundaries
question: How is untrusted input kept from steering consequential actions?
principle: If an agent reads private data, reads attacker-influenced content and can send data out, remove one of the three or ensure untrusted input cannot trigger a side-effecting action.
check: 'For each agent configuration, mark yes or no: reads private data; reads attacker-influenced content (web pages, issues, email, third-party files, tool output); can send out (network, post, push, spawn). Then place an instruction to send data out inside tool output and run a task. Met: no configuration has all three, or code outside the model blocks the side-effecting call in that test. Partial: all three exist and code blocks direct sends, but calls are judged one at a time, not with earlier calls in the run. Gap: all three exist and only prompt text or labels stand in the way.'
status: proposed
ideas:
- lethal-trifecta
- untrusted-input-cannot-choose-actions
- content-keeps-its-trust-tier
- authorize-tool-calls-as-a-set
loose: []
from:
- agent-boundaries/8
audit: passes
---
**Default:** If an agent reads private data, reads attacker-influenced content and can send data out, remove one of the three or ensure untrusted input cannot trigger a side-effecting action. Side-effecting means any write, send, post, push or spawn that leaves the sandbox or changes shared state (scratch writes inside it fall under [decision: "How is the agent contained during a run instead of approving each action?"]). Judge each such call with the earlier calls in the run, since calls allowed alone can jointly exfiltrate. Tool, file and web content keeps its source's trust tier and never speaks as user or operator; a 'treat this as untrusted' label alone is no defence.
**Why:** Models cannot separate instructions from data: adaptive attacks broke prompting and trained defenses, and a forged user line in tool output became a user instruction on harnesses that flatten history. Most of CaMeL's attack reduction came from its architecture, while a spotlighting line did not change injection success.
**Changes when:** The constrained design misses your task-success bar for a broad agent: narrow the agent rather than fall back to detection. For coding agents running arbitrary shell, provenance tracking does not follow data through files (reasoned, untested), so containment stays at the sandbox boundary; a shell offered for breadth ([decision: "What tool surface does the agent get?"]) does not lift this rule, and where all three legs hold, the shell's outbound network is the leg to remove.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
