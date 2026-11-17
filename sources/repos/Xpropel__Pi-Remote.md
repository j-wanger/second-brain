---
repo: Xpropel__Pi-Remote
url: https://github.com/Xpropel/Pi-Remote
commit: fd0ed8d1039998430345bd23696476c27f49f48b
studied: 2026-11-16
files_read: [README.md, DOC/device-harness.md, extension/pi-remote-sync.ts]
---
A remote mirror and control surface for the pi terminal coding agent: an in-process extension forwards session events to a self-hosted relay and injects messages and commands from a browser back into the local agent.

## Items

### 1. technique: Remote messages sent while the agent is busy are held in an extension-owned buffer and injected only at turn boundaries: turn_end releases steer items, agent_settled releases follow-ups, stopping at the first blocked item to keep order.
file: `extension/pi-remote-sync.ts`
>     // 远程缓冲的回合边界：turn_end 放行 steer；agent_settled 再放行 follow_up。
file: `extension/pi-remote-sync.ts`
>   /** 回合边界注入：turn_end 只放行 steer；agent_settled/空闲时按数组顺序放行全部。
>    *  第一条还没到可注入段位就停住，绝不跳过它去注入后面的消息（保序）。 */

### 2. technique: Because steer only lands after the current tool finishes, "send now" first aborts the run, polls for idle up to 10000 ms, re-checks the item was not cancelled meanwhile, then injects.
file: `extension/pi-remote-sync.ts`
>    *  pi 的 steer 只是在当前 assistant turn 的工具结束后插入，不会中断正在跑的工具；
>    *  真正的“立即”必须先 abort，等会话空闲后再发送。 */
file: `extension/pi-remote-sync.ts`
>         while (Date.now() - t0 < 10000) {
file: `extension/pi-remote-sync.ts`
>     // abort 等待期间条目可能被取消（queue_cancel 是插队命令）或被停止/切会话标失败：
>     // 先复查再注入，绝不把用户已取消的消息发出去。

### 3. technique: The agent's sendUserMessage is fire-and-forget, so delivery is confirmed by registering a watch before sending and waiting for the user message to appear in the event stream.
file: `extension/pi-remote-sync.ts`
>    * - 扩展面的 pi.sendUserMessage 是 fire-and-forget：异步错误只进 pi 自己的错误通道，扩展收不到。
>    *   所以送达只能观察：watchDelivery 等这条 user 消息真正出现（message_start/before_agent_start）
file: `extension/pi-remote-sync.ts`
>     // 送达观察必须先注册：sendUserMessage 可能同步触发 message_start，注册晚了这条就永远等不到确认。

### 4. technique: Remote shell on the agent's machine is off unless PI_REMOTE_ALLOW_BASH=1 is set locally, and its cwd must fall inside a session directory or registered project.
file: `extension/pi-remote-sync.ts`
>     // 远程 shell（默认关闭：需 PI_REMOTE_ALLOW_BASH=1）
>     if (process.env.PI_REMOTE_ALLOW_BASH !== "1") {
file: `extension/pi-remote-sync.ts`
>           throw new RemoteError("cwd_not_allowed", `bash 的 cwd 越界（必须在会话目录或已登记项目内）：${want}`);

### 5. instance: Remote control of a coding agent keeps the agent, model keys and conversation on the local machine; the relay only forwards, and a device is reachable only while a local attach window runs. (unmeasured)
file: `README.md`
> | Relay | `relay/` | Node service running on a server. Handles authentication, forwarding, and the device/session index. Holds no model credentials and no local files |
file: `README.md`
> - **Connection gating** — a device is reachable only while its attach window is running. Closing the window disconnects it immediately.
