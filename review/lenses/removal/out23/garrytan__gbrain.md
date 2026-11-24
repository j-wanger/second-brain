---
repo: garrytan__gbrain
lens: removal
---
## Items

### finding: Dropped having agents sharing one checkout commit via `git pull --rebase --autostash` and repo-wide adds; a crashed rebase stashed another agent's edits and a repair could silently revert them. Replaced by path-scoped commits and in-memory merges (the case to avoid)
file: `CHANGELOG.md`
> **Agents that share one brain checkout no longer stash, revert or ship each other's half-written files when they commit and push (#6530).** Skills and the committed `scripts/brain-commit-push.sh` used to run `git pull --rebase --autostash` and repo-wide adds in the shared working tree. A rebase that crashed or conflicted left `.git/rebase-merge` holding another agent's edits in its autostash, and a later "repair" could silently revert them. New `gbrain git commit-push` commits only the paths you name, merges a rejected push with the remote in memory, and moves the checkout fast-forward only.
limits: none stated (one issue, #6530; no count of affected runs)

### instance: Dropped relying on the prompt's "USE THIS in slugs" rule (plus a SELECT DISTINCT that erased collision evidence) to keep chunked sub-job slugs unique; the orchestrator now rewrites slugs itself in case the model drops the suffix (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> **Orchestrator-side slug rewrite, zero Sonnet trust.** `collectChildPutPageSlugs` no longer does `SELECT DISTINCT` (which would erase collision evidence). Instead it raw-fetches every (job_id, slug) pair, then for chunked children rewrites bare-hash6 slugs to `<hash6>-c<idx>` if Sonnet drops the chunk suffix. Two siblings can't collide even if Sonnet ignores the prompt's `USE THIS in slugs` rule.

### finding: Dropped ending an agent-run install on a passed-through question banner ("ask which mode they want"); the reply session cost 13 to 33 s, missing a 60 s target at 83.8 s. Settings are now relayed as in effect (the case to avoid)
file: `CHANGELOG.md`
> The wave 2 Cat 41 setup run (gbrain-evals v0.10.80) missed its 60 s wired-recall target at 83.8 s because each install session wired gbrain and then asked about search mode or automatic saving; the reply session cost 13 to 33 s while the agent applied a setting the fresh session did not need. Setup had passed `gbrain init`'s standalone output through unchanged: the search-mode "ask which mode they want" banner, a stale `harness_wiring` decision, "Reply 'defaults' to keep the recommended settings" and a `claude mcp add` quickstart for a step setup had just done.
limits: none stated (one eval setup run, wave 2 Cat 41)

### finding: Dropped stripping quotation marks from an unverifiable quote and keeping it as page text, which made inventions searchable memory; failing sentences are now quarantined whole. Invented claims in active memory fell from 17 to 2 of 17 (the case to avoid)
file: `CHANGELOG.md`
> When the nightly dream cycle turns a conversation into brain pages, a mechanical check compares each quote with the transcript. Until now, a quote it could not find lost its quotation marks and stayed on the page as ordinary text, so an invented sentence became searchable memory.
file: `CHANGELOG.md`
> | Invented claims in active memory (of 17) | 17 | 2 |
file: `CHANGELOG.md`
> The fixture was written alongside the check, so treat it as a regression pin, not a hallucination rate for a real model. Plain-prose inventions with no quote or number are not mechanically checkable and still get through.
file: `CHANGELOG.md`
> - `synthesize-verify.ts` checks sentence-sized claim units (sentences, list items, table rows) instead of bare quote spans, and quarantines a failing unit whole instead of removing its quotation marks.
limits: fixed three-cycle experiment (3 transcripts, a scripted model writing 13 supported and 17 invented claims); the authors call it a regression pin, not a hallucination rate for a real model
