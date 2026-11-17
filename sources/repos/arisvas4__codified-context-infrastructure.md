---
repo: arisvas4__codified-context-infrastructure
url: https://github.com/arisvas4/codified-context-infrastructure
commit: 0e931d2480741b0d0091598af27503400b2939d6
studied: 2026-11-16
files_read: [README.md, paper/README.md, quickstart/README.md, quickstart/constitution-factory/AGENT.md, quickstart/context-factory/AGENT.md, data/README.md, data/data-collection-methodology.md, case-study/CLAUDE.md, case-study/hooks-config.json, case-study/scripts/context-drift-check.py, case-study/scripts/validate-architecture.sh, mcp-server/server.py, data/case-study-excerpts/cs6-drop-system.md]
---
Companion repo to a single-developer experience paper on scaling coding-agent context for a 108,000-line C# game: an always-loaded constitution (CLAUDE.md), 19 trigger-routed specialist agents, and 34 on-demand spec documents served by a keyword-matching MCP server, plus a SessionStart drift detector and the log-mining scripts behind the paper's numbers.

## Items

### 1. finding: Across one project's agent logs, 2,801 human prompts led to 1,197 agent invocations and 16,522 agent turns (13.8 turns per invocation); 57% of classified invocations were project-specific agents
file: `README.md`
> | Agent amplification | 2,801 prompts → 1,197 agent invocations → 16,522 agent turns |
file: `data/data-collection-methodology.md`
> | Total agent invocations | 1,197 |
> | Total agent turns (user messages across all files) | 16,522 |
> | Average turns per invocation | 13.8 |
file: `data/data-collection-methodology.md`
> | Project-specific agents | 432 | 57% |
> | Built-in agents (Explore, general-purpose, Bash) | 325 | 43% |
file: `data/data-collection-methodology.md`
> Agent invocation counts, agent type breakdowns, and amplification statistics reported in the manuscript are derived exclusively from the Jan 17 -- Feb 16 period where complete agent chain data is available. Human prompt statistics (brevity, category distribution) use the full dataset.
limits: one developer, one project, observational, no control condition; agent stats only from the last 31 days; only 757 of 1,197 invocations could be typed; tool counts undercounted (first assistant response only); early JSONL lost and partly reconstructed; prompt categories by unvalidated keyword matching.

### 2. finding: The mature context infrastructure reached about 26,000 lines, a knowledge-to-code ratio of about 24%, for a 108,000-line system over 283 sessions
file: `paper/README.md`
> | Knowledge-to-code ratio | ~24% (1 line of documentation per 4 lines of code) |
> | Context infrastructure | ~26,000 lines across constitution + 34 specs + 19 agents |
file: `paper/README.md`
> This paper presents a three-component *codified context infrastructure* developed during construction of a 108,000-line C# distributed system
file: `paper/README.md`
> Quantitative metrics on infrastructure growth and interaction patterns across 283 development sessions are reported alongside four observational case studies
limits: single project; descriptive size metric with no outcome comparison; case studies are observational.

### 3. technique: A SessionStart hook diffs the last 10 commits against a subsystem code-to-doc map parsed from the MCP server, injects HIGH/MEDIUM drift warnings, suppresses LOW, and auto-dismisses after 2 showings per HEAD
file: `case-study/hooks-config.json`
>             "command": "python3 .claude/scripts/context-drift-check.py"
file: `case-study/scripts/context-drift-check.py`
> MAX_COMMITS = 10
> MAX_SESSIONS = 3
> MAX_LINES_PER_SESSION = 5000  # Cap for large session files
> DEBUG_SCORE_THRESHOLD = 50
> DISMISS_MAX_SHOWS = 2  # Auto-dismiss after showing N times without new commits
file: `case-study/scripts/context-drift-check.py`
>         # Check if ANY of this subsystem's docs were updated
>         missing_docs = [d for d in sub["docs"] if d not in all_doc_basenames]
>         if missing_docs:
>             priority = SUBSYSTEM_PRIORITY.get(sub["name"], "LOW")
>             if priority == "LOW":
>                 continue  # Suppress LOW priority drift entirely
file: `case-study/CLAUDE.md`
> - **HIGH**: Automatically update the flagged context docs before starting other work. Read the changed code files, update the doc, then proceed with the user's request.
> - **MEDIUM**: Mention the drift to the user in your first response and ask if they want to address it.
Note: the README says "A validation script checks all cross-references on every session start", but the shipped hook runs only the drift check; `validate-architecture.sh` is a manual checklist step.

### 4. technique: The same hook scores the last 3 session logs for debugging intensity (edit-build cycles x10, debug prompts x5, +30 if over 5 builds, cap 100) and at score 50 prompts the agent to record lessons in docs
file: `case-study/scripts/context-drift-check.py`
> MAX_SESSIONS = 3
> MAX_LINES_PER_SESSION = 5000  # Cap for large session files
> DEBUG_SCORE_THRESHOLD = 50
file: `case-study/scripts/context-drift-check.py`
>     score = min(100,
>         (edit_build_cycles * 10) +
>         (debug_prompts * 5) +
>         (30 if build_count > 5 else 0)
>     )
file: `case-study/scripts/context-drift-check.py`
>             f"If bugs revealed gaps in documentation, consider updating "
>             f"relevant context docs or agent descriptions with lessons learned."

### 5. technique: An MCP suggest_agent tool routes a task to a specialist by trigger keywords, weighting multi-word and rare triggers, returning confidence (high at score 4, medium at 2), should_invoke and a tie hint
file: `mcp-server/server.py`
>                 # Base score: multi-word triggers worth more
>                 base = len(trigger_words)
>                 # Uniqueness bonus: triggers in fewer agents score higher
>                 uniqueness = 1.0 / trigger_agent_count.get(trigger, 1)
>                 score += base * (1.0 + uniqueness)
file: `mcp-server/server.py`
>     confidence = "high" if top_score >= 4 else "medium" if top_score >= 2 else "low" if top_score >= 1 else "none"
file: `mcp-server/server.py`
>         result["disambiguation"] = f"Tied between {', '.join(tied)}. Check which files you're modifying to decide."

### 6. technique: Cold-memory retrieval is plain keyword scoring over a hand-written subsystem index: find_relevant_context returns the top 5 subsystems and up to 10 files from the top 3, instead of embeddings
file: `mcp-server/server.py`
>         for keyword in info["keywords"]:
>             if keyword in task_lower:
>                 score += 1
>                 matched_keywords.append(keyword)
file: `mcp-server/server.py`
>         "relevant_subsystems": matches[:5],  # Top 5 matches
>         "suggested_files": suggested_files[:10],  # Top 10 files
file: `README.md`
> 3. **Hot/cold memory separation.** The constitution (hot memory) is always present. Specifications (cold memory) are loaded on demand via MCP retrieval. This keeps token usage efficient while making deep context available when needed.

### 7. instance: Context is grown reactively: docs are written when agents make mistakes or a context search returns nothing, and specialist agents are added when a domain shows recurring failures (unmeasured)
file: `README.md`
> 5. **Iteratively grown, not designed upfront.** The infrastructure emerged from real development needs. Documents were created when agents made mistakes, not as a planning exercise. Start small and add context as patterns emerge.
file: `quickstart/README.md`
> - A domain has recurring failure modes (the AI keeps making the same category of mistake)
file: `data/case-study-excerpts/cs6-drop-system.md`
> This empty result is the trigger for documentation creation -- not a planned authoring process, but an emergent response to discovering that no coordination document exists for this subsystem.

### 8. instance: The always-loaded constitution routes work with prescriptive "MUST invoke" trigger tables, including post-change reviewer triggers, and keeps feature sections to 5-10 line breadcrumbs pointing to cold docs (unmeasured)
file: `case-study/CLAUDE.md`
> ### Automatic Triggers (MUST invoke if condition matches)
file: `case-study/CLAUDE.md`
> | Any file in `ECS/Systems/` | `code-reviewer-game-dev` |
file: `quickstart/constitution-factory/AGENT.md`
> 3. **Feature summaries are breadcrumbs** — 5-10 lines max per feature, with `See .claude/context/{feature}.md` cross-ref for depth. Never duplicate context doc content in CLAUDE.md.
file: `quickstart/constitution-factory/AGENT.md`
> 8. **Agent triggers use prescriptive language** — "MUST invoke if condition matches", not "can be used for". Include both automatic triggers (before work) and post-change triggers (after work).
