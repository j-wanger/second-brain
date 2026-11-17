---
repo: boyter__scc
url: https://github.com/boyter/scc
commit: 62ac0b03d79a19421b4fc31edc63687dc1e7e05d
studied: 2026-11-16
files_read: [README.md, mcp.go, processor/locomo.go]
---
A fast source-code counter (lines, complexity, COCOMO) that also runs as an MCP server for coding agents and includes LOCOMO, a heuristic model of the LLM cost to regenerate a codebase.

## Items

### 1. technique: MCP tools bound response size by default: per-file results capped at 10 per language, hotspot and coupling rows capped at 50, ranked strongest first, with -1 for unlimited
file: `mcp.go`
> 			mcp.Description("Maximum number of files to return per language when by_file is true. Defaults to 10. Set to -1 for unlimited."),
file: `mcp.go`
> 			mcp.Description("Maximum rows to return, strongest first — coupled files in per-file mode, file pairs in all-pairs mode. Defaults to 50. Set to -1 for unlimited."),

### 2. technique: A change-coupling tool gives an agent a file's "blast radius" from git history (P(file changes given target changed)) and tells it to call this before editing to find what else to read
file: `mcp.go`
> WITH 'file' — the target file's "blast radius": the other files that change together with it. Use this before editing a file to discover what else you will likely need to read or change. For the target, returns each coupled file with:
file: `mcp.go`
> - couple: P(this file changes | you changed the target), 0–100 — the blast-radius probability

### 3. technique: LOCOMO estimates LLM regeneration cost per file: 10 output tokens per line, 20 input tokens per line scaled by sqrt of complexity density, and a retry-cycle factor (about 1.9 to 2.6 cycles)
file: `README.md`
> | 1 | tokensPerLine | 10 | Average LLM output tokens per line of code |
> | 2 | inputPerLine | 20 | Base LLM input (prompt) tokens per output line |
file: `README.md`
> The iteration factor (cycles) scales both input and output tokens - it represents how many generation attempts the LLM needs. Simple code (~0.05 complexity density) produces ~1.9 cycles; complex code (~0.3 density) produces ~2.6 cycles. Use `--locomo-cycles` to override this with a fixed value.
file: `processor/locomo.go`
> 	return baseIterations + math.Sqrt(complexityDensity)*iterationWeight

### 4. instance: The cost model's stated limits: it prices regeneration of known code, not creation, ignores context reuse across files and test generation, and its pricing goes stale (unmeasured)
file: `README.md`
> **Important distinction:** LOCOMO estimates the cost to **regenerate** known code - essentially "given this exact codebase, how much would it cost to have an LLM produce it?" This is fundamentally different from the cost to **create** something from scratch, which involves exploration, architectural decisions, dead ends, debugging, and iteration that can cost orders of magnitude more.
file: `README.md`
> - **No context reuse.** Real LLM-assisted development shares context across files. The per-file model overestimates input tokens for large projects with shared patterns.
