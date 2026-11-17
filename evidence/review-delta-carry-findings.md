---
name: Re-review only the change since the last review
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
On later pushes, review only the change since the last reviewed state and carry earlier findings forward, rather than reviewing the whole change again.

## Sources
- notes/items/cognition-com-blog-multi-agents-working.md: Devin Review docs; unmeasured
- notes/items/gh-google-elephant-goldfish-model.md: a zero-findings exit never converged because fresh reviewers re-raise contested findings; the note proposes confirming only the change since the last round
- notes/items/epho-io-blog-code-review-agent-in-ci.md: follow-up review diffs from the last reviewed SHA to HEAD after an ancestor check, falls back to the whole diff after a force push, and never reposts a thread (unmeasured)

## History
- 2026-11-16 b52: created from Cognition's multi-agents-working post
- 2026-11-17 b68: Sources line from Elephant-Goldfish Model
- 2026-11-17 b72: Sources line from the epho CI review post
