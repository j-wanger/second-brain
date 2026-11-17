---
repo: ZiChuanLan__pi-purge
url: https://github.com/ZiChuanLan/pi-purge
commit: efb87cc06b0882ba90bd90e21413d1f7e1a65cbb
studied: 2026-11-16
files_read: [README.md, extensions/pi-purge.ts, package.json]
---
An extension for the pi coding-agent harness that rewrites the system prompt per session: prepend a custom prompt, strip the harness identity and docs sections, or replace everything with the custom prompt plus the working directory. The README frames it as a prompt-engineering experiment tool; the code's own comments and command description call it a session-level "破限" (jailbreak) switch.

## Items

### 1. technique: Surgical system-prompt editing locates sections by exact anchor strings; if an anchor is missing it leaves the prompt intact and records what was actually cut, rather than guessing boundaries after a harness update.
file: `extensions/pi-purge.ts`
> /** pi 文档段的起点与终点标记；任一处匹配不到就整段跳过，绝不猜边界。 */
> const HOST_DOCS_START = "Pi documentation (read only when the user asks about pi itself";
> const HOST_DOCS_END = "(e.g., tui.md for TUI API details)";
file: `README.md`
> `replace` finds both sections by exact wording. If a pi update rewords them, it leaves the prompt intact rather than cutting the wrong text — `/purge status` then reports `身份段 未匹配` (identity line not found) and behavior falls back to `append`. `strict` does no matching at all, so it behaves the same across pi versions.

### 2. instance: Tool schemas travel in the API `tools` parameter, not the system prompt, so the system prompt can be replaced wholesale (persona plus working directory only) without breaking tool use. (unmeasured)
file: `README.md`
> Tool schemas are passed through the API `tools` parameter rather than the system prompt, so tools keep working in every mode, including `strict`.
file: `extensions/pi-purge.ts`
> 			// 工具 schema 走 API 的 tools 参数，不依赖这段文字。

### 3. instance: For prompt A/B experiments, isolate the instructions under test as a single variable; appending to a long harness prompt gives a weak signal because later harness sections still carry weight, and other extensions or load order change what the model sees. (unmeasured)
file: `README.md`
> - `append` is the least invasive mode and usually the weakest signal: later sections of the harness prompt still carry a lot of weight, so differences can be small.
> - `replace` still leaves harness text behind, and other extensions may append their own prompt sections after this one runs. In practice `strict` is the only mode where the persona is not competing with other framing.
> - Extension load order affects what `before_agent_start` sees. Prefer recording `/purge status` output alongside any results you keep.

### 4. technique: A prompt-overriding hook is default-off and session-scoped: state lives only in memory, every session_start resets it to disabled, and nothing is persisted, so a stale override cannot leak into later sessions or other processes.
file: `extensions/pi-purge.ts`
> 	// 每个会话独立：新会话 / 恢复会话 / 热重载都从"关闭"开始
> 	pi.on("session_start", async (_event, ctx) => {
> 		enabled = false;
