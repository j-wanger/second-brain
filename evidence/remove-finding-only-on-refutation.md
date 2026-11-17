---
name: A verifier removes a finding only on refutation, not doubt
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Tell the verifier that the bar to remove a finding is a refutation, not a doubt, and make keep the default.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: verifier-prompt.ts; the post says it roughly doubled delivered recall in one comparison, no exact figures; fits only where a human reads the output later
- sources/repos/Piebald-AI__claude-code-system-prompts.md: a recall-biased verification phase marks a finding refuted only when constructible from the code (quoted line, invariant, existing guard) and keeps realistic uncertain ones as plausible; unmeasured

## History
- 2026-11-16 b39: created from the Kodus recall post
- 2026-11-17 b102: Sources line from the Claude Code system-prompts archive (repo path)
