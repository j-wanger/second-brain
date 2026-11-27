---
name: Offer clear, task-shaped tools, not one per endpoint
aliases: [fewer tools, consolidated tools, distinct tool purposes]
kind: principle
parent: tool-interface-is-context
theme: harness-engineering
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
  - {hub: context-budget, role: also}
relations:
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: removing tools can help; differs: that one keeps or retires aids by purpose and evidence, this one removes confusing duplicates while keeping alternatives that serve different needs"}
---
Offer clear, task-shaped tools with the least powerful suitable capability, removing confusing duplicates where that helps but keeping alternatives that serve different needs; neither a fixed small count nor one tool per endpoint is the goal.

## Implementations
- notes/items/arxiv-org-abs-2403-17134.md: RepairAgent shows a different small tool list per phase (understand 3, collect 7, fix 5), because a free GPT-3.5 agent "frequently got lost in aimless exploration"
- notes/items/arxiv-org-abs-2604-03515.md: the 13 scaffolds register 0 to 37 tools, but every autonomous agent covers the same four capability categories: read, search, edit, execute
- bound: sources/repos/QoderAI__better-harness.md: a high configured tool or server count is inventory, not a finding; a large catalog can be healthy when the host loads tools lazily, so remedies follow only demonstrated pressure (unmeasured)
- notes/items/anthropic-com-engineering-writing-tools-for-agents.md: search_logs instead of read_logs, schedule_event instead of three list and create calls (unmeasured)
- notes/items/gh-autocoderoversg-auto-code-rover.md: AutoCodeRover searches code by class and method through a search API instead of reading files (unmeasured)
- notes/items/gh-microsoft-playwright-mcp.md: only core tools are exposed by default, capability groups are added by flag, and skill-only tools are hidden from the protocol surface (unmeasured)
- notes/items/newsletter-pragmaticengineer-com-p-building-claude-code-with-boris-cherny.md: Claude Code keeps a small tool set and prunes it often, deleting tools and trying new ones (unmeasured)
- notes/items/gh-chromedevtools-chrome-devtools-mcp.md: the authors added a --slim flag exposing a reduced tool set with plain-text output beside about 20 tool files, which suggests the full set crowds agent context (inferred)
- +10 more like these: notes/items/arxiv-org-abs-2403-17134.md; notes/items/arxiv-org-abs-2606-17519.md; sources/repos/ChromeDevTools__chrome-devtools-mcp.md; sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md; sources/repos/OpenHands__codescout.md; sources/repos/R-Suresh__ToolChoiceConfusion.md; sources/repos/SprocketLab__librarydesignbench.md; sources/repos/akitaonrails__ai-memory.md; sources/repos/kirodotdev__KiroCrew.md; sources/repos/skillberry-ai__cap-evolve.md
- notes/items/arxiv-org-abs-2403-17134.md: RepairAgent's phase restriction is prompt-only: no executor check refuses a tool outside the current state, so it changes what the model is told, not what it may run (inferred from code)
- notes/items/arxiv-org-abs-2606-17519.md: against confusion among near-duplicate tools, which a shortlist cannot fix, the authors name deduplicating overlapping tools or guidance as the next step (unmeasured)
- sources/repos/ChromeDevTools__chrome-devtools-mcp.md: tool categories can be switched off by flag, and a slim mode exposes 3 tools (navigate, evaluate, screenshot) with one-line descriptions for basic tasks (unmeasured)
- sources/repos/Dicklesworthstone__mcp_agent_mail_rust.md: macro tools bundling several calls (start session, reserve-work-release) are recommended for speed and smaller models, granular tools for control (unmeasured)
- sources/repos/OpenHands__codescout.md: the CodeScout README claims an RL-trained localizer with only a Unix terminal and a finish tool is superior or competitive with 2-18x larger models; numbers are in the paper, not the repo (unmeasured here)
- sources/repos/R-Suresh__ToolChoiceConfusion.md: names tool choice confusion, causally unnecessary tools distracting an agent; the README claims a larger menu can raise wrong-tool calls, premature actions and tokens (unmeasured; the repo's own tables show premature calls near zero in every arm)
- sources/repos/SprocketLab__librarydesignbench.md: the library-author prompt asks for one call per intent that carries the whole task, defaults for the common case and dense examples over prose (unmeasured)
- sources/repos/akitaonrails__ai-memory.md: lessons drawn from earlier memory systems' trackers: 50+ tool-server tools burn context and confuse agents (unmeasured)
- sources/repos/kirodotdev__KiroCrew.md: a conductor that only analyzes, dispatches and organizes mounts only the platform's own servers and named skills; every new server or skill goes to workers (a design decision, unmeasured)
- sources/repos/skillberry-ai__cap-evolve.md: pitfalls.md: when an agent analyzes but never calls the write tool, move the action into a composite write tool and remove the raw primitives, since a wrapper beside its primitive leaves the failing path open (unmeasured)
- sources/web/engineering-atspotify-com-2025-11-context-engineering-background-coding-agents-p.md: a background migration agent is kept to very few tools and hooks, since each tool adds a dimension of unpredictability; git is exposed only as chosen subcommands, never push (unmeasured)

## History
- 2026-11-16 b49: created from Anthropic's writing-tools post as a child of tool-interface-is-context
- 2026-11-16 b53: refined with AutoCodeRover; statement unchanged
- 2026-11-16 f-b49: primary hub moved to agent-misuses-its-tools (accepted f-b49, verifier b49); old primary context-budget kept as also
- 2026-11-16 b58: refined with RepairAgent (two lines); phase-tool-lists and repairagent-ablation-state-machine attached; statement unchanged
- 2026-11-16 b60: refined with Playwright MCP; statement unchanged
- 2026-11-16 b61: refined with the Pragmatic Engineer interview on building Claude Code; statement unchanged
- 2026-11-17 b79: refined with chrome-devtools-mcp; statement unchanged
- 2026-11-17 b80: refined with the scaffold taxonomy; statement unchanged
- 2026-11-17 b81: refined with the enterprise tool-routing scaling paper; tool-routing-falls-with-catalog-size, confusion-gap-with-right-tool-present, shortlist-cut-catch-all-not-cross-cluster and cited-tool-selection-drops attached; statement unchanged
- 2026-11-17 b90: refined with the chrome-devtools-mcp repo; statement unchanged
- 2026-11-17 b92: refined with the mcp_agent_mail_rust repo study; statement unchanged
- 2026-11-17 b100: refined with the CodeScout repo study; statement unchanged
- 2026-11-17 b103: bound line from the better-harness repo study; statement unchanged
- 2026-11-17 b103: refined with the ToolChoiceConfusion repo; tool-menu-hurt-weak-model-not-strong attached as evidence+ and evidence-; statement 'Overlapping tools distract the agent' softened to 'can distract', since the stronger model kept full success with all 100 tools
- 2026-11-17 b105: refined with the LibraryDesignBench repo study; statement unchanged
- 2026-11-17 f-b103: ToolChoiceConfusion line marked as the README's unmeasured claim (verifier b103, log 14857): the repo's tables show premature calls near zero in every arm
- 2026-11-17 b111: refined with the ai-memory repo study; statement unchanged
- 2026-11-17 b125: dom-only-browser-tester (technique) attached from the WebTestBench repo study; statement unchanged
- 2026-11-18 b135: refined with the KiroCrew repo study; statement unchanged
- 2026-11-18 b146: refined with the OpenAI Agents SDK repo study; statement unchanged
- 2026-11-18 f-b146: openai__openai-agents-python line removed (verifier b146, log 19659): namespace size is about how many deferred schemas a tool search loads, not tools shaped to tasks; moved to small-always-loaded-layer, since defer-tool-definitions-to-search is at its counted-body cap
- 2026-11-18 b152: curated-tool-surface-raised-verdicts (evidence+) and below-hot-set-tool-cuts-hurt (evidence-) attached from the Reticle repo study; statement unchanged
- 2026-11-18 b156: Implementations line from the cap-evolve repo study; statement unchanged
- 2026-11-18 f-old: persistent-human-tool-test (technique) attached from the grep-vs-embeddings note (verifier b5, missed); statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-24 b185: refined with Spotify's background-agent context-engineering post; statement unchanged
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to scaffolding-expires-with-the-model)
- 2026-11-26 p: owner accepted proposal consolidate-tools-by-task@he-walkthrough-2026-11-26; statement replaced
- 2026-11-26 harness-engineering closeout: name replaced with the reviewer-accepted display name (review/harness-engineering-5-idea-rewordings-2026-11-26.md) after the signed rewording was accepted and pulled (33b07141)
- 2026-11-27 improving-the-harness closeout: relation why (to scaffolding-expires-with-the-model) revised per improving-the-harness/8 (sources/owner/2026-11-27-walkthrough-improving-the-harness-8-retiring-an-aid.md; review/improving-the-harness-8-metadata-2026-11-27.json); Atlas recording at the improving-the-harness theme closeout.
