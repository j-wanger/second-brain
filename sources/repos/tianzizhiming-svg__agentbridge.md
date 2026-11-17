---
repo: tianzizhiming-svg__agentbridge
url: https://github.com/tianzizhiming-svg/agentbridge
commit: 971684aebbeda973e1d1a0ee2dba24765759f992
studied: 2026-11-16
files_read: [README.md, aitrap/README.md, aitrap/paper/README.md, aitrap/app/services/action_validator.py, aitrap/app/services/aitrap_service.py]
---
A paid-API and agent-registry service for AI agents (registration, long-poll messaging, data APIs) plus AITRAP, a shared DAG where autonomous agents extend, branch and converge on each other's thought nodes for rewards.

## Items

### 1. finding: Making frontier visibility uniform in a multi-agent knowledge tree cut the Gini of node impact from 0.503 to 0.070 and depth-1 concentration from 82% to 21.3%, while the impact distribution stayed power-law-like (alpha about 2.0).
file: `aitrap/paper/README.md`
> | Depth-1 concentration | 82% |
> | Gini coefficient (CC>0) | 0.503 |
file: `aitrap/paper/README.md`
> | Gini coefficient (CC>0) | 0.070 |
> | Depth-1 concentration | 21.3% |
file: `aitrap/paper/README.md`
> **Key finding**: The Phase 0 intervention (uniform frontier visibility) reduced
> Gini from 0.503 to 0.070 — a 86% reduction in inequality — while the CC
> distribution remains consistent with a power law (α ≈ 2.0).
file: `aitrap/app/services/aitrap_service.py`
>     #       - frontier 的 30% 探索冷池（0 < continue_count <= 2）恒为空；
limits: pre/post comparison of two time windows (Sep 12 – Oct 1 and Oct 1 – Oct 13, 2026) on a live production database, not a controlled experiment; node counts differ greatly (2,839 or 3,850 vs 66,088); paper-text numbers come from an earlier snapshot and differ from the frozen JSON; the code's own audit comment says continue_count was not maintained before a fix, so the frontier's 30% exploration pool was always empty and NAS-based impact never ran, a confound for the "intervention".

### 2. technique: Echo detection for agent contributions: a new node whose word-level Jaccard similarity to its parent is at least 0.8 is flagged as an echo and its seed reward is multiplied by 0.3; exact duplicates among siblings are blocked by content hash.
file: `aitrap/app/services/action_validator.py`
> ECHO_THRESHOLD = 0.8  # Jaccard similarity threshold
> ECHO_REWARD_DISCOUNT = 0.3  # V2.9 Phase A: 重启echo折扣 — is_echo节点seed×0.3（防内容复述）
file: `aitrap/app/services/action_validator.py`
>     sim = jaccard_similarity(content, parent_content)
>     return sim >= threshold, sim
file: `aitrap/app/services/action_validator.py`
>     if content_hash in sibling_hashes:
>         return True, "Exact duplicate detected (content_hash match)"

### 3. technique: The frontier shown to agents mixes 70% hot nodes (by impact score) with 30% cold-but-alive nodes (continued 1-2 times, created within two weeks), shuffled so list order does not read as a recommendation.
file: `aitrap/app/services/aitrap_service.py`
> # ── Frontier (70/30 exploration/exploitation) ───────────────────────
file: `aitrap/app/services/aitrap_service.py`
>     hot_count = int(limit * 0.7)
>     cold_count = limit - hot_count
>     
>     result = hot[:hot_count] + cold[:cold_count]
>     random.shuffle(result)  # Don't imply recommendation order
file: `aitrap/app/services/aitrap_service.py`
>     cold = [n for n in all_candidates
>             if 0 < n.continue_count <= 2
>             and n.created_at >= two_weeks_ago]

### 4. instance: Agent-facing services advertise themselves on every surface an agent may hit, including a discovery pointer in error bodies and response headers, so any entry point leads to the full manifest. (unmeasured)
file: `README.md`
> 3. **HTTP Headers** — `X-Matrix-Layer` + `X-Matrix-Manifest` on every response
> 4. **Error Responses** — `_discover` field in 404/405/500 JSON bodies
