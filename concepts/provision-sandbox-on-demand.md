---
name: Restore execution using preserved recovery records
aliases: [lazy sandbox start, sandbox as cattle not pet]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: isolate-the-retry, type: overlaps, why: "shared: a crash in the place where work runs must not destroy the run's record; differs: here the session's records support recovering and rebuilding its execution environment; that one protects records across a retry"}
---
Keep the records a session needs to recover outside the execution environment that may crash. Rebuild the environment when needed, check what survived, and never let a rebuild undo a stop or revive expired authority.

## Implementations
- notes/items/anthropic-com-engineering-managed-agents.md: the session is an append-only event log outside the harness, and the sandbox sits behind one narrow interface, so a container that dies no longer takes the session with it (vendor design)
- sources/repos/vercel-labs__durable-harness.md: session state lives in a durable log while model-chosen commands run only in a virtual workspace or the session's own sandbox, never on the driving machine (unmeasured)
- bound: sources/repos/perplexityai__SPACE.md: a cold sandbox create costs seconds on the request path, so pre-booted paused-VM sandboxes wait in a warm pool; the cold on-demand create stays the correctness path and every miss falls back to it (unmeasured)

## History
- 2026-11-17 f-b64: created (verifier b64, log 9878): b64's store_gap said no idea covers provisioning execution environments lazily, which makes the outcome new; lazy-sandbox-cut-tail-latency-more and sandbox-provisioned-per-tool-call attached
- 2026-11-17 b122: refined with the E2B repo note; statement unchanged
- 2026-11-17 f-b122: verifier b122 (log 16973): E2B repo line removed; pausing keeps state inside the sandbox via snapshots; it neither keeps session state outside the sandbox nor creates the sandbox lazily; statement unchanged
- 2026-11-18 b162: refined with the durable-harness repo study; statement unchanged
- 2026-11-24 b182: bound line from the SPACE repo study (warm pool where cold creation is slow, on-demand kept as fallback); statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/4 (sources/owner/2026-11-26-walkthrough-harness-engineering-4-recovery.md); reviewer-accepted wording (review/harness-engineering-4-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to isolate-the-retry)
