---
repo: google__gvisor
url: https://github.com/google/gvisor
commit: 471d6dff5229b99208bf6fec985601067f1f9d69
studied: 2026-11-16
files_read: [README.md, AGENTS.md, g3doc/README.md, website/blog/2026-04-23-scaling-agentic-rl-sandboxes-to-the-millions-with-gvisor-at-tencent.md, website/blog/2026-04-15-magi-multi-agent-gvisor-isolation.md, website/blog/2026-09-17-systemd-in-gvisor.md, website/blog/2026-10-02-gvisor-cncf.md, sandboxexec/README.md, sandboxexec/proto/sandbox_options.proto, sandboxexec/proto/defaults.textproto, sandboxexec/sandbox/sandbox.go, sandboxexec/sandbox/oci.go, sandboxexec/sandbox/python/README.md, sandboxexec/sandbox/python/gvisor/sandbox.py, examples/sandboxexec/go/README.md, g3doc/user_guide/sdk/python.md, images/systemd-user/gnome-mcp/AGENTS.md, images/systemd-user/gnome-mcp/desktop_mcp.py, .agents/skills/gvisor-performance/SKILL.md, .agents/skills/gvisor-kernel-development/SKILL.md]
---
gVisor is a user-space Linux kernel and OCI runtime (`runsc`) for sandboxing untrusted code. Its recent blog posts and code cover sandboxing agent execution (agentic-RL at scale, multi-agent isolation), a programmatic exec-sandbox API, and an MCP server that lets an agent drive a sandboxed desktop.

## Items

### 1. finding: Across 74,379 side-by-side runs on agentic code datasets, gVisor post-fix accuracy was 86.91% vs 86.78% native runc (pre-fix 85.18%); runc itself fails about 13%
file: `website/blog/2026-04-23-scaling-agentic-rl-sandboxes-to-the-millions-with-gvisor-at-tencent.md`
> | **Total** | **74,379** | **86.78%** | **85.18%** | **86.91%** |
file: `website/blog/2026-04-23-scaling-agentic-rl-sandboxes-to-the-millions-with-gvisor-at-tencent.md`
> -   **Most "compatibility issues" should not be attributed to gVisor.** The
>     table clearly demonstrates that even under the native `runc` environment,
>     there is an inherent failure rate of about 13% (with an average correctness
>     of 86.91%). These failures largely stem from flaky test code, build
>     environment deficiencies, or limitations within the underlying datasets.
file: `website/blog/2026-04-23-scaling-agentic-rl-sandboxes-to-the-millions-with-gvisor-at-tencent.md`
> This post focuses on CPU-centric code execution and testing workloads. We will
> discuss gVisor compatibility verification and highlight representative issues,
> skipping implementation details like GPU support, image distribution, or cluster
> scheduling.
limits: contributed post by Tencent engineers; CPU-centric code execution and testing workloads only; "retries and cross-validation on core datasets" (not all); Multi-SWE-RL pass rate ~27% for both runtimes attributed to their eval framework still being adapted; the 13% figure is stated against 86.91% (the runsc post-fix average), not the runc column.

### 2. idea: Before blaming the agent sandbox for a failure, rerun the same task on an unsandboxed baseline; without it, background flakiness gets misattributed to the sandbox
file: `website/blog/2026-04-23-scaling-agentic-rl-sandboxes-to-the-millions-with-gvisor-at-tencent.md`
> Evaluating gVisor without a `runc` baseline could easily lead to
>     misattributing this 13% background failure rate as sandbox
>     incompatibilities.
file: `website/blog/2026-04-23-scaling-agentic-rl-sandboxes-to-the-millions-with-gvisor-at-tencent.md`
> However, running it 7 times under `runc` yielded **5 failures** (71%). This
> pointed to a user-space TOCTOU race condition in Gradle's parallel build: one
> subproject was still writing to `build/`, while another subproject's clean task
> was already trying to delete it.

### 3. instance: LLM-driven failure triage pipeline: baseline comparison, noise filtering, AI root-cause report as a structured document, then routing to bug / race / environment / test-case, with humans reviewing (unmeasured)
file: `website/blog/2026-04-23-scaling-agentic-rl-sandboxes-to-the-millions-with-gvisor-at-tencent.md`
> -   **Baseline Comparison Layer**: Run the same set of test cases in parallel
>     under `runc` and `runsc`, collecting complete execution logs and exit
>     statuses.
> -   **Difference Filtering Layer**: Filter out environmental noise and
>     non-deterministic outputs unrelated to the runtime, preserving samples that
>     only fail under gVisor.
> -   **AI Diagnostic Layer**: LLMs output structured root cause analysis reports
>     by combining logs and relevant source code.
> -   **Decision Routing Layer**: Route the reports into gVisor bugs, user-space
>     race conditions, environmental differences, or test case issues, providing
>     suggestions for fixes or workarounds.
file: `website/blog/2026-04-23-scaling-agentic-rl-sandboxes-to-the-millions-with-gvisor-at-tencent.md`
> Manual analysis does not scale, while hardcoded rules often break down on
> complex cases. AI agents fit naturally in the middle: they can take on most of
> the "read logs → categorize → locate → report" work, while human engineers still
> review the proposed approach and code.

### 4. finding: A sandbox `poll` semantic bug made the tmux server in each agent container burn 96.6% CPU under gVisor vs ~0% under runc; after the fix it dropped to 0%
file: `website/blog/2026-04-23-scaling-agentic-rl-sandboxes-to-the-millions-with-gvisor-at-tencent.md`
> The evaluation cluster's CPU utilization was unusually high. Investigation
> revealed that the `tmux` server in each Agent container was pegging a CPU core:
> under gVisor, CPU usage hovered at **96.6%**, while under `runc` it was
> practically **0%**.
file: `website/blog/2026-04-23-scaling-agentic-rl-sandboxes-to-the-millions-with-gvisor-at-tencent.md`
> After fixing this, the `tmux` CPU dropped from 96.6% to 0%. The impact goes far
> beyond `tmux` — any program relying on the `libevent` `poll` backend benefits
> from this.
limits: single case study from one deployment; no count of containers or duration stated.

### 5. idea: Sandbox the agent's core daemon so it can modify itself, but keep the policy engine and credentials outside the sandbox; sandbox individual tools and subsystems separately
file: `website/blog/2026-04-15-magi-multi-agent-gvisor-isolation.md`
> -   **Sandbox the core daemon**: The need for the agent to be able to **change
>     its own environment** to debug or update itself is a very powerful feature.
>     To do so, the agent requires effectively root control over its own core code
>     and configuration. Therefore, **sandboxing the entire agent's core daemon**
>     makes sense: the agent can leverage its own intelligence to make itself
>     better, while still being confined to a box. That box is useful because:
>     -   Destructive changes can be **rolled back**.
>     -   The agent's **policy engine can live outside** the core sandbox. This
>         prevents the agent from changing the policy engine's policies
>         maliciously.
>     -   Relatedly, sensitive **credentials can live outside** the core sandbox.
>         This ensures that all credential use is mediated through components the
>         agent can't modify. This includes API keys, crypto wallet keys for
>         agentic commerce, and user-authenticated browser sessions.
file: `website/blog/2026-04-15-magi-multi-agent-gvisor-isolation.md`
> For autonomous agents, you don't just need a strong sandbox, you also need
> **strong policies around *when* and *what* to sandbox**. As a sandboxing
> technology, gVisor does not help you with these decisions. gVisor only
> **enhances the level of security of the sandboxing capabilities that the agent
> already has**. Thus, **gVisor is *necessary*, but not *sufficient***.

### 6. technique: The exec-sandbox API defaults to no network and an environment holding only PATH, so host env vars (and secrets in them) are not inherited unless passed explicitly
file: `sandboxexec/sandbox/sandbox.go`
> func newOptions(opts ...Option) (*Options, error) {
> 	options := &Options{
> 		network:    NetworkModeNone,
> 		workingDir: "/",
> 	}
file: `sandboxexec/sandbox/oci.go`
> // baseEnv is prepended to the process environment unless SkipBaseEnv is set.
> var baseEnv = []string{"PATH=/bin:/usr/bin:/usr/local/bin"}
file: `sandboxexec/proto/sandbox_options.proto`
> message MountOptions {
>   // By default, host mounts are structured as an overlay. If passthrough is
>   // enabled, the host path is mounted directly into the sandbox and writes
>   // persist to the host.
>   bool passthrough = 1;
> }
file: `examples/sandboxexec/go/README.md`
> *   **Default Network Isolation**: `NetworkModeNone` prevents untrusted data
>     from exfiltrating over the network.

### 7. technique: Computer-use MCP tools return the resulting screenshot plus an OCR list of on-screen text with click coordinates from every action, instead of relying on the model to request screenshots or call find_text
file: `images/systemd-user/gnome-mcp/desktop_mcp.py`
> Returning the screenshot from the action itself is the single highest-value
>   thing in this file. "Screenshot after every action" is a rule the model has
>   to remember and will stop obeying under pressure; making the action hand
>   back its own result removes the opportunity to forget.
file: `images/systemd-user/gnome-mcp/desktop_mcp.py`
> find_text exists, and the model does not call it -- given a screenshot it
>   guesses a coordinate instead, because guessing is always available and
>   calling a tool is a decision. So do not make it a decision: every time the
>   model sees the screen it also sees the list of things on the screen and
>   where they are. Visual grounding stops being on the critical path for
>   anything that has a label.

### 8. technique: No-op detection: a 64x64 greyscale screen hash flags "SCREEN UNCHANGED" after an action, and 3 identical no-effect calls in a row raise an error telling the agent to stop repeating
file: `images/systemd-user/gnome-mcp/desktop_mcp.py`
>   Downscaling to 64x64 greyscale first means a blinking text caret or a
>   one-pixel focus ring does not read as "the screen changed", while a menu
>   opening or a panel switching obviously does.
file: `images/systemd-user/gnome-mcp/desktop_mcp.py`
> # How many identical no-op actions in a row before the tool refuses.
> STUCK_LIMIT = int(os.environ.get("STUCK_LIMIT", "3"))
file: `images/systemd-user/gnome-mcp/desktop_mcp.py`
>   if stuck:
>     _recent.clear()
>     raise ValueError(
>         f"{summary} -- and the screen has not changed for {STUCK_LIMIT} "
>         "identical calls in a row, so this is doing nothing. Stop "
>         "repeating it. Look at the last screenshot and either aim "
>         "somewhere else, use find_text to locate what you want, or "
>         "reconsider whether this is the right control."
>     )

### 9. technique: Coordinates cross the tool boundary normalized to 0-1000 per axis (the convention the model emits), a grid in the same units is drawn on screenshots, and out-of-range errors explain the convention
file: `images/systemd-user/gnome-mcp/desktop_mcp.py`
> # Every coordinate crossing the MCP boundary is normalized: 0-1000 across the
> # width and 0-1000 down the height, independently, regardless of the real
> # resolution.
> #
> # This is the convention Qwen-VL models emit.
> NORM = 1000
> 
> # A grid ruled in those same units, so the picture and the API agree: ten
> # columns and ten rows, labelled 100..900. Set SCREENSHOT_GRID=0 to turn it off.
file: `images/systemd-user/gnome-mcp/desktop_mcp.py`
>         f"({x}, {y}) is out of range: coordinates are normalised, so both x "
>         f"and y must be 0-{NORM} -- x=0 is the left edge and x={NORM} the "
>         f"right edge, y=0 the top and y={NORM} the bottom. Take another "
>         "screenshot and read the position off the grid."

### 10. technique: Screenshots for the model are re-encoded under a 90000-byte cap, trying palette PNG at 256/128/64 colours before JPEG, because the vision model resamples to a fixed patch grid anyway
file: `images/systemd-user/gnome-mcp/desktop_mcp.py`
> SHOT_MAX_BYTES = int(os.environ.get("SHOT_MAX_BYTES", "90000"))
file: `images/systemd-user/gnome-mcp/desktop_mcp.py`
>   Applies both to the images the tools return and to saved files. A vision
>   model resamples to a fixed patch grid regardless, so bytes past the point
>   where compression artefacts vanish buy nothing -- but they cost bandwidth
>   on every action and disk on every save.
file: `images/systemd-user/gnome-mcp/desktop_mcp.py`
>   for colours in (256, 128, 64):
>     yield "PNG", {"img": img.quantize(colors=colours).convert("P")}
>   for quality in (85, 70, 55, 40):
>     yield "JPEG", {"img": img, "quality": quality, "optimize": True}

### 11. instance: Agent instructions require answers to cite the on-screen label they were read from and forbid filling a plausible answer from memory (unmeasured)
file: `images/systemd-user/gnome-mcp/AGENTS.md`
> Answer with what you actually read on the screen, and make sure you have read
> the **label** attached to a value and not merely a value that happened to be
> near it. Interfaces put many labelled fields side by side, and more than one
> will often look like a plausible answer. Say which label you took your answer
> from, so it can be checked.
file: `images/systemd-user/gnome-mcp/AGENTS.md`
> If you could not get there, say which step failed and what the screen showed
> instead. Never fill in a plausible-looking answer from memory: the screenshot is
> the only source of truth you have, and an answer you did not read off it is
> worse than no answer.

### 12. instance: A coding-agent skill requires performance claims as raw benchstat output, running until n≥16 per side or p<0.01, including no-change results (unmeasured)
file: `.agents/skills/gvisor-performance/SKILL.md`
> As a rule of thumb, you should run benchmarks until `n≥16` on each side or
> `p<0.01`, whichever happens first. Signs to push `n` further include a standard
> deviation larger than 5% on microbenchmarks. Seeing `~` (indicating no
> statistically-significant change) is normal and expected for benchmark metrics
> where we expect no improvement nor regressions, and should therefore be included
> as well for completeness.
