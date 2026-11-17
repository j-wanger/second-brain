---
repo: KKKKhazix__agent-autoloop
url: https://github.com/KKKKhazix/agent-autoloop
commit: 9a6826ab89e1cac1fa12020a9dea50336837f258
studied: 2026-11-16
files_read: [README.en.md, AGENTS.md, docs/protocol.md, worker/contract.ts, worker/worker.ts, protocol/validate.ts, kernel/decide.ts, kernel/query.ts]
---
A local hub that runs command-line agents (Claude Code, Codex, ACP agents, any CLI) in the background: events and cron rules dispatch one-round runs, agents report through a structured block in their final message, and questions go to the human as cards while no agent process runs. The kernel is a deterministic, event-sourced decision function over SQLite.

## Items

### 1. technique: external event text never enters the prompt; it goes to a context file marked as data, the prompt gets only source, type, identifier-only subject and link, and unknown event fields are rejected
file: `worker/contract.ts`
> // The one thing an Agent has to get right, and what a worker makes of it: what a run is told, and how its last message
> // is read. Only what the hub itself knows goes in the prompt: where each event came from, its type, subject and link,
> // all checked at the door. What people wrote stays in the context file, marked as data. Everything else an Agent wants
> // of the hub it writes in a receipt, so it needs no tool, no key and no connection to the hub at all.
file: `protocol/validate.ts`
>   // The subject and link go into the Agent's prompt, so neither may carry words: a subject is an identifier, a link a
>   // web address in plain ASCII (anything else percent-encoded).
>   if (!/^[A-Za-z0-9#._:\/@-]*$/.test(event.subject)) throw new InputError("subject 只能用字母、数字和 # . _ : / @ -");
file: `protocol/validate.ts`
>   for (const name of Object.keys(given)) if (!FIELDS.includes(name)) throw new InputError(`不认识的字段：${name}`);
file: `README.en.md`
> - **Code / data split**: Like parameterized SQL. Issue titles, bodies, and other external text are written only to a local data file, never into the prompt, which carries only character-checked types, IDs, and links; `rules.json` alone decides which agent runs, in which folder, and with what access. Events carrying `cwd`, `agent`, or `access` fields are rejected outright.

### 2. technique: a hop counter bounds agent-triggers-agent chains; events an agent emits inherit the run's hops plus one, and past 8 hops the kernel records the event, dispatches nothing and notifies the human
file: `kernel/decide.ts`
> const MAX_HOPS = 8;
file: `kernel/decide.ts`
>   const tooDeep = event.hops > MAX_HOPS;
file: `kernel/decide.ts`
>       const sent = ingest(draft, rule.emits.source, { ...event, hops: hopsOf(draft, run) + 1 });
file: `README.en.md`
> - **Hop circuit breaker**: Like packet TTL in networking. Events returned by an agent can dispatch more agents, and the hop count keeps growing — across human questions and scheduled follow-ups too — and an agent cannot reset it. Past 8 hops, the kernel records the event, stops dispatching, and sends you a notice card.

### 3. technique: an agent never blocks waiting for a human; it ends the round with a question plus an `about` note to its future self, and the answer resumes the same session, which is told to re-check current facts first
file: `worker/contract.ts`
>     "- 不要停下来等回答。要问人就把问题写进回执、结束这一轮；回答来了会再派给你，接着这个会话。",
file: `worker/contract.ts`
>       ? ["这一轮是来接着做回答过的决定（answers）：先读它的 about，核实当前事实，再接着做。"]
file: `README.en.md`
> - **Zero-cost wait**: The process exits while waiting for your call, and the waiting state lives in SQLite, so the agent does not stay alive. If you reply three days later, no agent process runs and no tokens are spent in the meantime — only the lightweight hub waits in the background; your answer resumes the original conversation.

### 4. technique: the agent's whole interface to the hub is its final message: first line is the outcome (a FAILED or NOTHING prefix), and an optional fenced JSON receipt carries ask, notice, resolve, later and events
file: `worker/contract.ts`
> const FAILED = ["没跑成", "FAILED"];
> const NOTHING = ["没事可做", "NOTHING"];
> const RECEIPT_FIELDS = ["ask", "notice", "resolve", "later", "events"];
file: `README.en.md`
> The hub asks only one thing of an agent: **put your result in your final message**. When the job is done, a one-line conclusion is enough. To ask you something, the agent appends an `agent-autoloop` block:

### 5. technique: an unparseable receipt triggers a repair turn in the same session that forbids redoing work or calling tools and asks only for the last message rewritten; if that fails the conclusion stands and the human is told
file: `worker/contract.ts`
> export const repairPrompt = (problem: string) =>
>   `你上一条消息的回执读不懂（${problem}）。你做过的事不要重做，也不要调用任何工具，` +
>   "只把最后一条消息按格式重写一遍：第一行是结论，末尾一个标记为 agent-autoloop 的代码块，里面是合法的 JSON。";
file: `README.en.md`
> If the JSON is invalid, the hub has the agent rewrite just that final message in the same session, without repeating completed work. If rewriting also fails, it keeps the original conclusion and tells you the receipt was not applied (a plain command has no session, so it goes straight to this).

### 6. instance: questions and notices to the human are rationed and written for a reader who sees neither code nor the conversation (unmeasured)
file: `worker/contract.ts`
>     "- ask 和 notice 会打断人，能不发就不发。写给不看代码、也看不到这一轮对话的人：" +
>       "出了什么事，现在恢复没有，有什么影响，要他做什么或你的建议。不写技术缩写、状态码、文件路径和内部编号。" +

### 7. instance: core changes are reviewed by an agent that did not write them, given only the code and not the author's conclusions, and asked three fixed questions (unmeasured)
file: `AGENTS.md`
> 改 `kernel/`、`worker/`、`protocol/`、`host/` 的 PR，合并前让一个没写这段代码的 Agent 审一遍：只给它代码，不给作者的结论。它要回答三句：改的函数还有谁在用；接外部程序的有没有真实运行记录；同类问题别处还有没有。
