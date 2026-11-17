---
name: A proxy model turns a free-text answer into calls code checks
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Let the working agent answer in free text; a separate proxy model converts it to JSON calls, code checks each against the real API, and after 5 failed tries the working agent redoes its answer.

## Sources
- sources/repos/AutoCodeRoverSG__auto-code-rover.md: app/agents/agent_proxy.py and app/search/search_manage.py (unmeasured)

## History
- 2026-11-17 b88: created from the AutoCodeRover repo copy
