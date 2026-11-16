---
name: Before isolation, agents read answers through git and raw-file fetches
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Before isolation, one model's runs made 2,108 git show calls across 326 tasks and 318 raw-file fetches across 54; isolation cut tasks with answer-file access from 103 to 0 locally and 49 to 0 on the network.

## Sources
- notes/items/arxiv-org-abs-2609-08149.md: Tables 6, 7; a 28-host denylist still left 604 git_apply_patch and 155 read_solution_tmp operations, and self-hosted git, proxies and direct IPs get through by design

## History
- 2026-11-16 b18: created from SWE-Bench Pro Verified
