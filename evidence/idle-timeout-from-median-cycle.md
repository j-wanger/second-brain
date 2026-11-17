---
name: Set an agent's idle timeout from its observed cycle times
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Once at least 3 agent cycles are observed, set the idle timeout to 3 times the median cycle time, bounded to 30-600 seconds; before that, use the base timeout.

## Sources
- sources/repos/Dicklesworthstone__claude_code_agent_farm.md: claude_code_agent_farm.py; unmeasured

## History
- 2026-11-17 b91: created from the claude_code_agent_farm repository
