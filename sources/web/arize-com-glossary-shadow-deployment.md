---
url: https://arize.com/glossary/shadow-deployment/
title: "What Is A Shadow Deployment"
publisher: "Arize AI"
published: "undated (page copyright 2026)"
fetched: 2026-11-24
source_type: docs
method: web wave 3 for the thinnest v2 decisions (review/lenses/web3/result.json); quotes re-fetched verbatim by an independent checker; heading claim-checked
---
Web source: What Is A Shadow Deployment (Arize AI, undated (page copyright 2026)).

## Items

### 1. technique: A shadow run of a multi-turn agent stops matching the live conversation after the first differing response; shadow the single-turn parts, stub write-capable tools, and use canary exposure for whole-session behaviour
url: https://arize.com/glossary/shadow-deployment/
> In a multi-turn agent, turn two depends on what the incumbent said.
> It works poorly for long sessions, because the shadow conversation diverges from the real one after the first differing response.
> Stub, sandbox, or restrict tools to read-only, or shadow mode becomes an incident.
> Shadow the single-turn parts, and rely on canary exposure for anything that depends on a full session.
limits: Vendor glossary with no author, date or data; states a mechanism without measuring it.
decision: improving-the-harness/7 (condition): The rule's shadow stage grades only decisions up to the first divergence; changes with session-level effects need a canary to be graded, not just shadow.
