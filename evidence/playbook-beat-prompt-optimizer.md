---
name: An accumulated playbook beat a prompt optimizer
kind: finding
attached_to:
  - {to: append-only-memory, as: evidence+}
  - {to: note-is-a-bet, as: evidence-}
---
A playbook grown by merged deltas raised an app benchmark average from 42.4 to 59.4 offline against 46.4 for a prompt optimizer, and finance from 69.1 to 81.9 against 72.5, with about 82% less latency and 75% fewer rollouts.

## Sources
- notes/items/arxiv-org-abs-2510-04618.md: ACE Tables 1, 2 and 4; without the reflector and multi-epoch training it scored 55.1 (Table 3); the released code only adds bullets, so gains likely come from accumulation (inferred)
- notes/items/gh-ace-agent-ace.md: ACE repo README restates the latency and rollout cuts; AppWorld code not in the repo, unchecked
- sources/repos/ace-agent__ace.md: a second ACE repo study; the README also reports online -91.5% latency and -83.6% token cost against Dynamic Cheatsheet, with no trial counts or model versions

## History
- 2026-11-16 b29: created from ACE
- 2026-11-16 b31: Sources line from the ACE repo; statement unchanged
- 2026-11-17 b110: Sources line from the ACE repo study
- 2026-11-18 f-assess: attached to note-is-a-bet as evidence- (assessment item 6): a playbook that only accumulated specific bullets, never pruned, beat a concise optimized prompt, so a few notes did not beat many here
