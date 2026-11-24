This is the Bash branch of a Claude Code PreToolUse hook for the coordinating ("seat") session, which launches long-running lane tools: builders, reviewers and CI waiters. The seat relies on each launched tool's completion notification to wake it and decide the next step, so the hook refuses lane-tool launches that would not produce that notification. The configuration lists which tools and flags count as lane launches.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/lib/waking-config.mjs` lines 9-23

```js
/** chosen: two days keeps recent queues visible without waking for parked lanes. */
export const OPEN_LANE_AGE_MS = 48 * 60 * 60 * 1000;
/** chosen: a half-hour wake bounds unattended queue delays. */
export const WAKE_INTERVAL_MINUTES = 30;
/** chosen: after a quarter-hour, questions must not freeze the queue. */
export const OWNER_WINDOW_MS = 15 * 60 * 1000;
/** chosen: only launches whose completion advances a nana lane need a task notification. */
export const LANE_TOOL_LAUNCHES = [
 { tool: "pi-worker", flag: "--brief" },
 { tool: "pi-worker.mjs", flag: "--brief" },
 { tool: "pi-review", flag: "--item" },
 { tool: "pi-review.mjs", flag: "--item" },
 { tool: "claude-review.mjs", flag: "--item" },
 { tool: "nana-ci-wait.mjs", flag: "--tip" },
];
```

`packages/nana-pack/lib/waking-guards.mjs` lines 65-119

```js
const deny = reason => ({ hookSpecificOutput: { hookEventName: "PreToolUse", permissionDecision: "deny", permissionDecisionReason: reason } });
const base = word => word.split(/[\\/]/).pop();

function launches(command) {
 return splitCommand(command).segments.some(segment => {
  const words = tokens(segment.text, true);
  let index = commandIndex(words);
  // setsid is not one of the gate parser's transparent wrappers.
  if (base(words[index] ?? "") === "setsid") {
   index++;
   while (words[index]?.startsWith("-")) index++;
   index += commandIndex(words.slice(index));
  }
  if (/^node(?:\.exe)?$/.test(base(words[index] ?? ""))) {
   index++;
   while (words[index]?.startsWith("-")) index++;
  }
  const tool = base(words[index] ?? "");
  const args = words.slice(index + 1);
  return !args.includes("--help") && LANE_TOOL_LAUNCHES.some(entry => entry.tool === tool && args.some(arg => arg === entry.flag || arg.startsWith(`${entry.flag}=`)));
 });
}

function detaches(command) {
 let quote = "", live = "";
 for (let i = 0; i < command.length; i++) {
  const char = command[i];
  if (char === "\\" && quote !== "'") { i++; continue; }
  if (quote) { if (char === quote) quote = ""; continue; }
  if (char === "'" || char === '"') { quote = char; live += " "; } else live += char;
 }
 return /(?:^|[\s;()])(?:[^\s;()]*\/)?(?:nohup|setsid|disown)(?:\s|$)/.test(live) || /(?<![&<>])&(?![&>])/.test(live);
}

/** No hook asks for permission: each either denies/blocks or abstains. */
export function wakingDecision(payload, { role, now = Date.now(), lanes, readTranscript, readIssues } = {}) {
 if (LAUNCHER_ROLES.includes(role) || role !== undefined) return null;
 if (payload?.hook_event_name === "Stop") {
  if (payload.stop_hook_active === true) return null;
  const reasons = [];
  if (Object.hasOwn(payload, "session_crons")) {
   const open = lanes();
   if (open.length && !payload.session_crons?.some(armed)) reasons.push(`Open lanes: ${open.join(", ")}. Arm a recurring wake with CronCreate, firing at least every ${WAKE_INTERVAL_MINUTES} minutes, whose prompt checks each lane and advances anything ready or stalled; if this session is not the seat, end the turn again.`);
  }
  const writing = writingReason(payload.last_assistant_message, readIssues);
  if (writing) reasons.push(writing);
  return reasons.length ? { decision: "block", reason: reasons.join("\n\n") } : null;
 }
 if (payload?.hook_event_name !== "PreToolUse") return null;
 if (payload.tool_name === "Bash") {
  const input = payload.tool_input;
  if (typeof input?.command !== "string" || !launches(input.command)) return null;
  if (input.run_in_background === true && !detaches(input.command)) return null;
  return deny("Run it as its own background call, so its exit wakes the seat.");
 }
```
