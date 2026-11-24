---
name: On 415 SWE-bench Verified tasks, gold edits grew with human-time difficulty but two GPT-4o agents' patches (MASAI, Agentless) grew far less
kind: finding
attached_to:
  - {to: understanding-not-editing-limits-agents, as: evidence-}
---
On 415 SWE-bench Verified tasks with GPT-4o agents, gold diff size rose from 18.8 (Easy) to 102.6 (Hard), while MASAI's patches rose only from 23.1 to 41.2 and Agentless's from 19.6 to 28.9. Descriptive table, no test.

## Sources
- sources/repos/ARiSE-Lab__understanding-apr-agents.md: GPT-4o hunk-statistics table; buckets are SWE-bench Verified annotator time buckets; agent sizes include unresolved attempts

## History
- 2026-11-23 b181: created; edit size tracked the human-time buckets here, which cuts against size being a poor difficulty gauge
- 2026-11-24 f-b181: verifier b181 (log 23258): name narrowed to the two agents whose numbers the note shows (MASAI, Agentless); statement unchanged
