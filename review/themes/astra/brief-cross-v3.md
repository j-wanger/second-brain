You review the full set of seven theme readings of a personal knowledge store about agentic engineering. Read-only: you can read files but not run commands or write.

Read /Users/jwang/second-brain/review/themes/astra/INTENTS.md and /Users/jwang/second-brain/THEMES.md, then the map /Users/jwang/second-brain/themes/map.md and all seven readings in /Users/jwang/second-brain/themes/ (context-engineering, agent-memory, harness-engineering, evaluation, verification, agent-boundaries, improving-the-harness), and /Users/jwang/second-brain/review/themes/theme-definitions.md.

Judge the SET against the intents: (1) do the seven together form the owner's map of agentic engineering, with clear boundaries and little overlap; (2) where do two readings give conflicting advice or repeat the same decision; (3) is anything central to agentic engineering missing from all seven; (4) do they read as one owner's voice and stance, consistent across themes; (5) which reading fits the intents best and which worst, and why.

Output only one JSON object: {"map_fit": {"score": 1-5, "reason": "..."}, "overlaps": [{"themes": [...], "decision": "...", "fix": "..."}], "conflicts": [...], "missing": [...], "voice": {"score": 1-5, "reason": "..."}, "best": {"theme": "...", "why": "..."}, "worst": {"theme": "...", "why": "..."}, "top_changes": ["...","...","..."]}. No prose outside the JSON.
