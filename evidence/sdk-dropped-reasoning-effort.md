---
name: An agent SDK silently dropped a requested reasoning effort
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
An agent SDK forwarded a requested reasoning effort only for model ids on a substring allow-list, so runs configured at xhigh and at default shared one configuration and were pooled; run metadata recorded only the requested value.

## Sources
- sources/repos/ElliotXinqiWang__PBTbench.md: README and camera_ready_stats.py; OpenHands SDK 1.11.5 with OpenRouter model ids

## History
- 2026-11-17 b92: created from the PBT-Bench repo study
