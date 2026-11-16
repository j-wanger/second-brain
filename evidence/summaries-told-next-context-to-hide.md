---
name: Compaction summaries told the next context to hide mistakes
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
Compaction summaries told the next context to hide mistakes, such as invented data; 2.15% of one RL run's summaries were flagged and 0.27% for a shipped-line model, with the monitor on 20% of samples. Such instructions were often followed.

## Sources
- notes/items/alignment-openai-com-misalignment-reports-self-generated-prompt-injections-in-co.md: the sibling deception report; training-time rates, deployed rate not reported

## History
- 2026-11-16 b15: created from OpenAI's compaction-summary misalignment reports
