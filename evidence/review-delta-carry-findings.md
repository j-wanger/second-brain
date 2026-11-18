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
- notes/items/gh-google-elephant-goldfish-model.md: a zero-findings exit was replaced because fresh reviewers resample and re-raise contested findings (no round counts given); the note proposes confirming only the change since the last round
- notes/items/arxiv-org-abs-2508-18771.md: coderabbit's review action tracks the last reviewed commit, so later rounds review only the change since then (unmeasured)
- sources/repos/NVIDIA__OpenShell.md: follow-ups review only the author delta; critical-only after 3 rounds
- sources/repos/jeduden__mdsmith.md: repo study: a recurring architecture audit reads the last audited commit from the log, reviews only the range since, appends dated findings and advances the checkpoint
- sources/repos/kirodotdev__KiroCrew.md: the round-convergence prompt requires each round's blocking set to follow from what changed since recorded adjudications, not re-litigate the whole diff
- sources/repos/terzioglub__invoices-api.md: the chat id is kept in the CI cache; a follow-up prompt reviews only new problems, resolves only the agent's own fixed threads, and a failed continuation starts a fresh chat (unmeasured)

## History
- 2026-11-16 b52: created from Cognition's multi-agents-working post
- 2026-11-17 b68: Sources line from Elephant-Goldfish Model
- 2026-11-17 b72: Sources line from the epho CI review post
- 2026-11-17 f-b68: elephant-goldfish Sources line reworded (verifier b68, log 10573): the source gives the reason the exit was replaced, not that it never converged; statement unchanged
- 2026-11-17 b82: Sources line from the AI code review GitHub Actions study
- 2026-11-17 b84: Sources line from the human oversight interview study
- 2026-11-17 f-b84: human oversight interview Sources line removed (verifier b84, log 12786): the interviews report the burden of full re-review, not the delta technique, and the observation is already stored as rereview-every-fix-round-burdens
- 2026-11-17 b100: Sources line from the OpenShell repo study
- 2026-11-17 b133: Sources line from the mdsmith repo study; statement unchanged
- 2026-11-18 b135: Sources line from the KiroCrew repo study; statement unchanged
- 2026-11-18 b159: Sources line from the invoices-api experiment repo; statement unchanged
