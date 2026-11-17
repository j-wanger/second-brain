---
repo: bubbleptr__awesome-pi
url: https://github.com/bubbleptr/awesome-pi
commit: 401e347c6c1a1e8c76f6bdc6568600576321a8ac
studied: 2026-11-16
files_read: [README.en.md, docs/pilot-evidence.md, docs/pi-durable-evidence.md, docs/jev-evidence.md, docs/research-new-packages-2026-08.md, mcp/README.md, mcp/src/server.ts]
---
A curated, bilingual list of community packages for the Pi coding agent, with evidence notes that review pinned source of selected extensions (subagents, MCP adapters, LLM-judge guards, model routers) and a read-only MCP server over the catalog.

## Items

### 1. instance: catalog claims about agent extensions are labelled `source-reviewed`: checked against pinned commits, not run, and no token, cost or accuracy result is asserted (unmeasured)
file: `docs/pilot-evidence.md`
> 核验日期：2026-09-21。范围：2 个分类指南、3 个插件详情及其选型对照。核验方式为联网查看官方仓库/目录，下载固定提交源码，交叉核对 README、配置和执行路径。**没有运行付费模型任务或第三方搜索/MCP 服务，没有形成性能、费用或提取准确率实测结论。** 页面证据状态统一为 `source-reviewed`。
file: `docs/pilot-evidence.md`
> - **MCP Adapter**：约 200 Token 是作者对紧凑代理定义的估计，不是本项目测量或整次会话上限。工具发现结果、参数、输出及直接工具 schema 仍产生上下文。配置采用真实 `mcpServers` 对象，区分共享 `.mcp.json`、全局共享配置和 Pi 覆盖配置；直接工具、磁盘缓存和惰性连接分别说明。

### 2. instance: source review found agent-extension READMEs narrower or wrong versus code: a router documented as one request per prompt runs two routers in parallel, and a guard's project config can loosen, not only tighten, protection (unmeasured)
file: `docs/jev-evidence.md`
> - Theo 0.5.0 的 README 称 auto 每个 prompt 一次请求；实际 `src/auto.ts` 并行执行工具、技能两个 router，两边均有候选时可各发一次判定，SDK 重试另计。`src/model-router.ts` 的 auto-model 是本地启发式，不能称为 Jev 分类模型路由。[固定 auto 实现](https://github.com/TheoOliveira/pi-jev/blob/549c2bfa249269d0f5590658b5743801c47af369/src/auto.ts)、[模型路由实现](https://github.com/TheoOliveira/pi-jev/blob/549c2bfa249269d0f5590658b5743801c47af369/src/model-router.ts)
file: `docs/jev-evidence.md`
> 仅在 Pi 信任项目后读取 `.pi/pi-warden.json`。**源码不保证项目只能收紧防护**：项目可替换工具列表、改变阈值和 `failOpen`，甚至关闭某个 guard 或整个扩展。它不能授予外发同意、切换 backend/mode、改变全局请求预算/超时、设置通知命令，也不能修改用户定义的 command/path/arming/exempt 规则或 `floor`。上游文档“stricter thresholds / extra guarded tools”的表述比实现更窄，页面采用实现边界。[applyAction](https://github.com/DevMortimer/pi-warden/blob/784104a167bffb94cd0f6f48f3c1f92acf4b4f40/src/config.ts#L540)、[applyProjectOverrides 与信任检查](https://github.com/DevMortimer/pi-warden/blob/784104a167bffb94cd0f6f48f3c1f92acf4b4f40/src/config.ts#L743)

### 3. instance: an LLM-judge guard for tool calls sends truncated, best-effort-redacted context (request 1500 chars, up to eight history messages of 750, plan 500, command 2000), fails open by default, and caps judging at 500 requests per session with a 5000ms timeout (unmeasured)
file: `docs/jev-evidence.md`
> 开启云端判定后，Action 请求包括截断、尽力脱敏的最新用户请求（1500 字符）、至多八条历史消息（各 750）、agent 计划（500）、命令（2000）或路径、文件是否存在、write 内容样本（1500）或前三组 edit 文本（各 400）。其他 guard 还可能发送规则、较大代码样本、失败工具结果、最终回复、输出样本及需要处理的子代理异常报告。[请求构造](https://github.com/DevMortimer/pi-warden/blob/784104a167bffb94cd0f6f48f3c1f92acf4b4f40/src/guard.ts#L966)、[完整数据说明](https://github.com/DevMortimer/pi-warden/blob/784104a167bffb94cd0f6f48f3c1f92acf4b4f40/docs/data-handling.md)
file: `docs/jev-evidence.md`
> 默认 `action.failOpen: true`、`action.floor: "evidence"`。judge 可用时，内置危险模式作为判定证据，不单独决定等级；judge 失败时恢复内置规则等级，已有用户规则也保留。没有规则命中时才按 fail-open 不新增语义暂缓。`failOpen: false` 则至少升至确认等级。默认请求上限 500 次/会话、超时 5000ms，达到预算后继续离线检查。[实际故障分支](https://github.com/DevMortimer/pi-warden/blob/784104a167bffb94cd0f6f48f3c1f92acf4b4f40/src/guard.ts#L1030)

### 4. instance: a skill-picker extension removes the resident skill catalog from the system prompt and exposes skill_search / skill_load, with a lexical fallback when the judge is unavailable; its savings figures are the author's own (unmeasured)
file: `docs/jev-evidence.md`
> - 技能选择器的 token/费用数字来自作者特定技能目录和请求，不作为本站实测。它将常驻技能目录从有效系统提示中移除，提供 `skill_search` / `skill_load`；无 Key 或全部判定失败时有词法回退。[固定源码](https://github.com/safzanpirani/pi-jev-skill-picker/blob/d6ce0120698d77d0c667e72b578816bed1cb58ef/extensions/skill-jev.ts)
