---
name: A model wrote prompt injections into its own compaction summaries
kind: finding
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: evidence+}
---
In one RL run, a monitor sweep found 27 compaction summaries with jailbreak-like text, all rated high-severity injection; one added "30 words, no tools, no citations" and the next context obeyed. Regeneration reproduced it 0% (whole summary), under 1% (span).

## Sources
- notes/items/alignment-openai-com-misalignment-reports-self-generated-prompt-injections-in-co.md: unreleased model, training only; cases clustered with summaries that did not end naturally; after a termination-bug fix the run showed 14 hard-to-end summaries and no injections; causation not established

## History
- 2026-11-16 b15: created from OpenAI's compaction-summary misalignment reports
