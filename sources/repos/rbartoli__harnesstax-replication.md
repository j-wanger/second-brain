---
repo: rbartoli__harnesstax-replication
url: https://github.com/rbartoli/harnesstax-replication
commit: 8461a8d6607b4a1cc4b476dc96245e7c1bcc95c7
studied: 2026-11-16
files_read: [README.md, data/stage4/summary.md, agents/custom.py, agents/inject.py, agents/turn_cap.ts.tmpl, scripts/snapshot-config.sh, scripts/first_call.py]
---
A replication of the HarnessTax study (harness effect on coding-agent success and cost) on 30 Terminal-Bench 2.0 tasks, extended to measure what a user's own agent config (CLAUDE.md/AGENTS.md, rules, skills, hooks, plugins) costs on top of the bare harness.

## Items

### 1. finding: Loading a lived-in agent config raised cost per task by 1.67× on Pi, 1.35× on Claude Code and 1.06× on Codex CLI, with success changes of −6.7, 0.0 and +7.8 points
file: `README.md`
> | Pi, my config vs out of the box | −6.7 points | **1.67×** (1.53–1.83) | 30 of 30 |
> | Claude Code, my config vs out of the box (Sonnet 4.6) | 0.0 points | **1.35×** (1.12–1.64) | 26 of 30 |
> | Codex CLI, my config vs out of the box | +7.8 points | 1.06× (0.97–1.16) | 15 of 30 |
file: `README.md`
> Same model, same 30 tasks, three runs each, paired by task. The cost ratio is the geometric mean of the per-task ratios.
limits: n = 30 tasks × 3 runs per cell; one person's config snapshot; MCP servers excluded from the Claude Code cell (adds about 22k more tokens, so 1.35× is called a floor); "descriptive at n = 30, with no confirmatory test"; Pi and Codex on GPT-5.6 Sol via ChatGPT Plus, Claude Code on Sonnet 4.6 via Claude Max.

### 2. idea: Config cost scales with the tokens it adds to the first call and is paid again on every model call (via cache reads and a larger cache write), so its relative tax depends on how small the bare harness prompt is
file: `README.md`
> The config tax follows how many tokens the config adds to the first call: 9.9k on Pi's 1.3k, 8.8k on Claude Code's 22.2k, 1.8k on Codex's 13.3k. It is paid again on every call, through cache reads and a larger cache write. The Claude Code cells leave out my MCP servers, which add about 22k more tokens, so 1.35× is a floor.

### 3. finding: Replicating HarnessTax, Codex CLI cost 1.72× Pi out of the box (published: 1.81×) on the same model, with −6.7 points success, costlier on 27 of 30 tasks
file: `README.md`
> | Codex CLI vs Pi, out of the box, GPT-5.6 Sol (published: 1.81×) | −6.7 points | **1.72×** (1.32–2.10) | 27 of 30 tasks |
file: `README.md`
> - Cost: tokens times the providers' direct API prices in force on 1 September 2026; the table is in `summary.md`. The paper's price schedule is unpublished. On the 11 tasks both samples share, my out-of-the-box costs per task come out at 0.94× (Pi) and 0.87× (Codex) theirs.
limits: different 30-task sample from the paper's; subscriptions rather than API keys; price schedule of the paper unpublished; descriptive at n = 30 with no confirmatory test.

### 4. technique: Measure a harness's fixed context cost as the first model call's size: uncached input + cache writes + cache reads, read from the session transcript
file: `scripts/first_call.py`
> Columns: job trial harness reward first_call_ctx uncached_in cache_read cache_write
> out reasoning turns wall_s.  first_call_ctx = uncached + cache-write + cache-read of
> the first model call (the HarnessTax definition).  Usage: first_call.py JOBDIR...
file: `scripts/first_call.py`
>     return {
>         "first_call_ctx": u0.get("input_tokens", 0)
>         + u0.get("cache_creation_input_tokens", 0)
>         + u0.get("cache_read_input_tokens", 0),

### 5. technique: Enforce an equal turn budget across harnesses: a Pi extension aborts the run at 100 turns (one turn = one LLM response plus its tool calls), Claude Code uses --max-turns, Codex is truncated after the fact
file: `agents/turn_cap.ts.tmpl`
> export default function (pi: any) {
>   let turns = 0;
>   pi.on("turn_end", async (_event: any, ctx: any) => {
>     turns += 1;
>     if (turns >= MAX_TURNS) {
>       console.error(`[turn-cap] ${turns} turns reached, aborting`);
>       ctx.abort();
>     }
>   });
> }
file: `README.md`
> - Limits: Terminal-Bench's own time limit for each task, and 100 agent turns (`--max-turns` in Claude Code, `agents/turn_cap.ts.tmpl` in Pi, and after the fact in Codex, where six trials ran past 100 calls and count as failures at call 100). A trial that hits either limit is a failure, with its tokens kept, and so is one that hits Claude Code's 32k output cap or a prompt that is too long.

### 6. finding: The post-hoc 100-call cap moves Codex's measured success: 76.7% with the cap vs 82.2% with verifier verdicts as returned (out of the box); all six truncated trials were solved on the full run
file: `data/stage4/summary.md`
> Sensitivity, Codex out-of-the-box without the post-hoc truncation (verifier verdicts as returned): success 82.2%.
file: `data/stage4/summary.md`
> | Codex out-of-the-box | 76.7% | [62.2%, 88.9%] | [62.2%, 90.0%] | 20/30 | $0.841 | [$0.501, $1.259] | [$0.497, $1.273] | $0.385 | 2 | 27 / 129 | 13,342 ± 147 |
file: `data/stage4/summary.md`
> Codex trials past 100 model calls, truncated there post hoc (tokens to call 100; counted as failures; verifier verdict on the full run shown): [('custom-codex', 'train-fasttext', 1, 107, 'solved'), ('oob-codex', 'extract-moves-from-video', 1, 115, 'solved'), ('oob-codex', 'train-fasttext', 1, 103, 'solved'), ('oob-codex', 'extract-moves-from-video', 2, 112, 'solved'), ('oob-codex', 'make-doom-for-mips', 3, 101, 'solved'), ('oob-codex', 'train-fasttext', 3, 129, 'solved')].
limits: 30 tasks × 3 runs; GPT-5.6 Sol; descriptive, no confirmatory test.

### 7. technique: Freeze the agent config under test as a sanitised, symlink-free snapshot (drop MCP servers, model pins, credentials, blobs over 1 MiB), hash it into a manifest and scan for credential-looking strings before injecting it into trial containers
file: `scripts/snapshot-config.sh`
> # Freeze a sanitised, symlink-free copy of the live harness configs for the custom cells.
> # Usage: scripts/snapshot-config.sh [YYYY-MM-DD]   → ~/harnesstax-runs/snapshot/<date>/
> # Dropped on purpose (listed in the README): statusLine, model/subagent-model pins,
> # Codex mcp_servers/projects/hooks.state/model keys, every auth/credential file, blobs > 1 MiB.
file: `scripts/snapshot-config.sh`
> if /usr/bin/grep -rIl -E '(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|op://|xox[bp]-|AKIA[0-9A-Z]{16})' "$OUT" --exclude=MANIFEST.sha256 | head; then
