---
repo: Dicklesworthstone__mcp_agent_mail_rust
lens: measure
docs_read: [benches/BUDGETS.md]
---
## Items

### finding: Running the agent supervisor (ATC) on the send-message path cost +0.17% p95 in shadow mode and +4.02% p95 live versus no supervisor (205.78ms baseline), inside a 5% overhead gate.
file: `benches/BUDGETS.md`
> | `mail_send_no_atc` | `205.78ms` | `189.28ms` | `213.61ms` | `+0.00%` | `205.78ms` |
> | `mail_send_atc_shadow` | `206.13ms` | `200.13ms` | `286.77ms` | `+0.17%` | `216.07ms` |
> | `mail_send_atc_live` | `214.05ms` | `197.38ms` | `291.76ms` | `+4.02%` | `216.07ms` |
file: `benches/BUDGETS.md`
> variants and enforces that `shadow` and `live` stay within `5%` p95 overhead of
> `mail_send_no_atc`.
limits: "Initial checked-in capture (`2026-04-18`)", one host; p99 rose more (213.61ms to 286.77/291.76ms) than p95; the doc's 2026-08-18 era note says 2026-02 operational baselines do not reproduce on current gate hardware.
