---
repo: reticlehq__reticle
lens: removal
---
## Items

### instance: Dropped advertising every registry tool (48) on the extended MCP surface, capping it at 30 and the default at 18, because editors budget MCP tools by count across servers (Cursor 40); the unmeasured capabilities-tool bet left the default set (unmeasured) (the case to avoid)
file: `CHANGELOG.md`
> - **The advertised tool surface is capped: 18 tools by default, 30 on `all`.** Editors budget MCP tools as a COUNT shared across every connected server — Cursor allows 40 in total — so advertising 48 from one server can push a user's other servers out or get this one dropped wholesale. Because the budget is a count and not a byte size, trimming parameter prose buys nothing back; only advertising fewer names does.
file: `CHANGELOG.md`
> `reticle_capabilities` leaves the default set: it was added as an explicit bet that orientation replaces exploratory snapshots, its own comment named the measurement that would settle that bet, and that measurement was never run — when the budget turns into a hard count, the unproven entry is the one that gives way.

### finding: Dropped a delegated verification harness reporting only its verdict word; its checks had caught a refund at 1/100th of its amount, fired twice, and a 422, yet the calling agent reported no defect. Each check now carries what decided it (the case to avoid)
file: `CHANGELOG.md`
> Found by running the same merchant-dashboard journey with an agent and with the Harness and comparing every call. The Harness's own checks had caught a refund sent at 1/100th of its amount, fired twice, and a settings save refused with a 422, but its report kept only the verdict word, so the calling agent reported no defect. Each check in the report now carries what decided it: every channel that disagreed, and any write that failed with its response.
limits: none stated (one merchant-dashboard journey)

### finding: Dropped replaying every saved flow first when the harness drives a named persona's journey, because the replays took most of its time on flows unrelated to the journey (the case to avoid)
file: `CHANGELOG.md`
> With a persona, the Harness no longer replays every saved flow first (most of its time, on flows unrelated to the journey), and a replay that stops at a step marked destructive is reported as not run instead of as a regression.
limits: none stated (no timings given)

### finding: Dropped an agent-run `init` turning on network body capture by default; the first drive buffered a workspace's login tokens and customer payloads before anyone chose it. Kept as an opt-in, since `init` runs unattended (the case to avoid)
file: `CHANGELOG.md`
> - **`@reticlehq/server` — `reticle init` no longer turns on network body capture.** It wrote `captureNetworkBodies: true` into the app's `vite.config`, and the first drive after an install therefore buffered every request and response body. Reported by a workspace whose client UI proxies authenticated API traffic through Vite: their login tokens and customer payloads were in the daemon's buffer before anyone had chosen that. The capability is worth having — without a body, a write that answers 2xx grades `outcome_unread`, because a 200 describes the transport and not the result — but that argues for the capability, not for the default. `init` runs unattended, and the person who knows the data is sensitive is not in the room when it does.
limits: none stated (one reporting workspace)

### finding: Dropped a model-driven drive stopping as "goal met" once the page showed the goal's quoted end text; a broken checkout showing "charged $133.60" while charging full price was reported met. The model's finish verdict now decides (the case to avoid)
file: `CHANGELOG.md`
> - **`@reticlehq/server` — a Harness drive no longer calls its goal met because the page shows the goal's end text.** When the page showed the quoted end after a check held, the drive stopped on its own before the model's `finish`. That skipped the platform's last check on the drive's own writes. On a broken checkout the page said "charged $133.60" while the order went out at full price, and the drive reported the goal met. The drive now tells the model to finish and keeps the verdict that finish gives. The step budget bounds a model that does not finish.
limits: none stated (one broken-checkout case)

### finding: Dropped returning an empty changed-file list on any git error in agent-facing tools; a mistyped ref, shallow clone or wrong directory each produced a confident "nothing to re-verify". Failure is now reported; only the CI gate still degrades, explicitly (the case to avoid)
file: `CHANGELOG.md`
> `changedFilesSince` returned `[]` on any git error, and its comment gave the reason: the CLI gate "degrades to 'no changes' and the gate simply passes, never crashes CI". That is right for `reticle gate --since main`. It is wrong for the two MCP tools, where an empty diff is not a degradation but an **answer the agent acts on** — a mistyped ref, a shallow clone with no history, or a daemon outside the repository each produced a confident "nothing to re-verify", in the tools whose entire job is saying what still needs checking.
limits: none stated

### finding: Dropped holding an MCP tool call open for a whole delegated drive; the client's 60-second timeout cut off nearly every drive, leaving no run id, and retries paid twice. It now returns a run id after a bounded wait (the case to avoid)
file: `CHANGELOG.md`
> - **`@reticlehq/server`: a Harness drive no longer has to finish inside one tool call.** `reticle_verify { action: "explore" }` held the call open for the whole drive, so an MCP client's 60-second timeout cut nearly every drive off: the agent got no run id, the daemon kept driving and spending Harness credits, and a retry paid for a second drive. The call now starts the drive, waits up to `wait` seconds (default 45, at most 240) and answers either the full result or `{ status: "running", runId, steps, lastLine }`.
limits: none stated
