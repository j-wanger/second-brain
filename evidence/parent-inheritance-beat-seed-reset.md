---
name: Building on the parent beat rewriting the seed each round
kind: finding
attached_to:
  - {to: build-on-the-surviving-parent, as: evidence+}
---
Parent inheritance added +0.238 held-out accuracy (one model) and +0.222 (another) over seed-reset; four raw failures with inheritance beat seed-reset with a full clustered summary by +0.157. On public tasks the effect dropped to +0.088.

## Sources
- notes/items/arxiv-org-abs-2610-41157.md: Sec. 4.1, 1,750 preregistered runs; five of seven primary tasks hid rules from the seed, favouring accumulation; task models are single calls on 16-36 examples. A bigger proposer gave no clear gain, and lineage under it gave +0.380 (Sec. 4.2)
- conflicts with: resampling-matches-evolution

## History
- 2026-11-16 b19: created from the lineage-versus-feedback factorial
- 2026-11-16 f-b19: moved from search-from-an-archive to build-on-the-surviving-parent (verifier b19, log 2283: neither arm keeps an archive and the winner is selection=best); conflicts-with line kept
