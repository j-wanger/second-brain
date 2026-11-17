---
repo: humanlayer__12-factor-agents
url: https://github.com/humanlayer/12-factor-agents
commit: d20c728368bf9c189d6d7aab704744decb6ec0cc
studied: 2026-11-16
files_read: [README.md, content/factor-03-own-your-context-window.md, content/factor-05-unify-execution-state.md, content/factor-07-contact-humans-with-tools.md, content/factor-08-own-your-control-flow.md, content/factor-09-compact-errors.md, content/factor-10-small-focused-agents.md, content/factor-12-stateless-reducer.md, content/appendix-13-pre-fetch.md, workshops/2025-05/sections/final/src/agent.ts, workshops/2025-05/sections/final/src/server.ts, workshops/2025-05/sections/final/src/state.ts, workshops/2025-05/sections/final/baml_src/agent.baml]
---
An essay-style guide ("12-factor agents") of design principles for production LLM agents, plus a workshop codebase (TypeScript + BAML) that builds a small calculator agent following those principles. Almost no measurements; its value is a set of ideas, a few of them carried out in the workshop code.

## Items

### 1. idea: Treat the context window as a format you own: instead of the standard chat-message list, render the agent's history in a custom, token- and attention-efficient format, and choose what to store vs. what to show the model.
file: `content/factor-03-own-your-context-window.md`
> While this works great for most use cases, if you want to really get THE MOST out of today's LLMs, you need to get your context into the LLM in the most token- and attention-efficient way you can.
file: `content/factor-03-own-your-context-window.md`
> The XML-style format is just one example - the point is you can build your own format that makes sense for your application. You'll get better quality if you have the flexibility to experiment with different context structures and what you store vs. what you pass to the LLM. 
file: `content/factor-03-own-your-context-window.md`
> 2. **Error Handling**: Include error information in a format that helps the LLM recover. Consider hiding errors and failed calls from context window once they are resolved.

### 2. technique: The agent keeps one event list (the thread) and serializes it for each model call as XML-like blocks named by the event's intent, with each data field as a "key: value" line, sent as a single user message.
file: `workshops/2025-05/sections/final/src/agent.ts`
>     serializeOneEvent(e: Event) {
>         return this.trimLeadingWhitespace(`
>             <${e.data?.intent || e.type}>
>             ${
>             typeof e.data !== 'object' ? e.data :
>             Object.keys(e.data).filter(k => k !== 'intent').map(k => `${k}: ${e.data[k]}`).join("\n")}
>             </${e.data?.intent || e.type}>
>         `)
>     }
file: `workshops/2025-05/sections/final/baml_src/agent.baml`
>         You are working on the following thread:
> 
>         {{ thread }}
> 
>         What should the next step be?

### 3. technique: Pause between tool selection and tool invocation: the loop executes low-risk tools inline, but returns the thread (to be persisted and resumed by webhook) when the model picks a high-stakes tool or a human-facing intent, so a human can approve first.
file: `workshops/2025-05/sections/final/src/agent.ts`
>             case "divide":
>                 // divide is scary, return it for human approval
>                 return thread;
file: `content/factor-08-own-your-control-flow.md`
> **Example** - the number one feature request I have for every AI framework out there is we need to be able to interrupt 
> a working agent and resume later, ESPECIALLY between the moment of tool **selection** and the moment of tool **invocation**.

### 4. idea: Unify execution state with business state: derive "current step", "waiting on human" and similar from the event thread itself, so the thread is the single serializable source of truth that can be resumed or forked from any point.
file: `content/factor-05-unify-execution-state.md`
> In reality, you can engineer your application so that you can infer all execution state from the context window. In many cases, execution state (current step, waiting status, etc.) is just metadata about what has happened so far.
file: `workshops/2025-05/sections/final/src/agent.ts`
>     awaitingHumanResponse(): boolean {
>         const lastEvent = this.events[this.events.length - 1];
>         return ['request_more_information', 'done_for_now'].includes(lastEvent.data.intent);
>     }

### 5. idea: Feed tool errors back into context so the model can self-heal, but cap consecutive errors (about 3) and then break out, restructure the context, or escalate to a human, because repeated raw errors make agents spin out.
file: `content/factor-09-compact-errors.md`
> You may want to implement an errorCounter for a specific tool call, to limit to ~3 attempts of a single tool, or whatever other logic makes sense for your use case. 
file: `content/factor-09-compact-errors.md`
> I'm sure you will find that if you do this TOO much, your agent will start to spin out and might repeat the same error over and over again. 

### 6. idea: Keep each agent small and focused (3-10, maybe 20 steps) inside a mostly deterministic system, because as context grows the model is more likely to lose focus; widen scope only as models prove reliable.
file: `content/factor-10-small-focused-agents.md`
> The key insight here is about LLM limitations: the bigger and more complex a task is, the more steps it will take, which means a longer context window. As context grows, LLMs are more likely to get lost or lose focus. By keeping agents focused on specific domains with 3-10, maybe 20 steps max, we keep context windows manageable and LLM performance high.

### 7. idea: Pre-fetch context the model will almost certainly ask for: call the predictable tool deterministically and put its result in context, removing that tool from the model's choices and saving a round trip.
file: `content/appendix-13-pre-fetch.md`
> #### If you already know what tools you'll want the model to call, just call them DETERMINISTICALLY and let the model do the hard part of figuring out how to use their outputs

### 8. technique: Unit-test the next-step prompt: BAML tests feed a fixed serialized thread to the DetermineNextStep function and assert on the chosen intent.
file: `workshops/2025-05/sections/final/baml_src/agent.baml`
> test MathOperation {
>   functions [DetermineNextStep]
>   args {
>     thread #"
>       <user_input>
>         can you multiply 3 and 4?
>       </user_input>
>     "#
>   }
>   @@assert(intent, {{this.intent == "multiply"}})
> }
