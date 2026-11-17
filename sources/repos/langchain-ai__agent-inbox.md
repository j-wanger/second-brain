---
repo: langchain-ai__agent-inbox
url: https://github.com/langchain-ai/agent-inbox
commit: f1616f3e7998e7e4fd574545b9558554d88d9c49
studied: 2026-11-16
files_read: [README.md, src/components/agent-inbox/types.ts, src/components/agent-inbox/hooks/use-interrupted-actions.tsx, src/components/agent-inbox/contexts/ThreadContext.tsx]
---
A Next.js web inbox that lists LangGraph threads paused on human-in-the-loop interrupts and sends human decisions back to resume them.

## Items

### 1. technique: A fixed interrupt contract: the agent emits an action request plus per-interrupt flags allowing accept, edit, respond or ignore; the human reply is one typed response used to resume the paused thread.
file: `src/components/agent-inbox/types.ts`
> export interface HumanInterruptConfig {
>   allow_ignore: boolean;
>   allow_respond: boolean;
>   allow_edit: boolean;
>   allow_accept: boolean;
> }
file: `src/components/agent-inbox/types.ts`
> export type HumanResponse = {
>   type: "accept" | "ignore" | "response" | "edit";
>   args: null | string | ActionRequest;
> };
file: `src/components/agent-inbox/contexts/ThreadContext.tsx`
>       return client.runs.create(threadId, graphId, {
>         command: {
>           resume: response,
>         },
>       }) as any; // Type assertion needed due to conditional return type
file: `README.md`
> When the Agent Inbox sends a response, it will always send back a list with a single `HumanResponse` object in it.

### 2. technique: An "edit" with no changes made is sent to the agent as "accept", and an empty free-text response is dropped, so the agent sees the reviewer's real intent rather than a no-op edit.
file: `src/components/agent-inbox/hooks/use-interrupted-actions.tsx`
>             if (r.type === "edit") {
>               if (r.acceptAllowed && !r.editsMade) {
>                 return {
>                   type: "accept",
>                   args: r.args,
>                 };
file: `src/components/agent-inbox/hooks/use-interrupted-actions.tsx`
>             if (r.type === "response" && !r.args) {
>               // If response was allowed but no response was given, do not include in the response
>               return [];
>             }
