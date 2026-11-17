---
repo: neu-se__llmorpheus
url: https://github.com/neu-se/llmorpheus
commit: eb910ed45b524737bffd45af3fbae03d212ae1ab
studied: 2026-11-16
files_read: [README.md, templates/template-full.hb, src/generator/MutantGenerator.ts, src/model/CachingModel.ts, src/model/ReplayModel.ts, src/model/Model.ts]
---
A research prototype that uses an LLM to propose mutants for mutation testing of JavaScript/TypeScript packages, feeding them to a modified StrykerJS; not an agent, but its LLM-call harness shows generate-then-validate and record/replay patterns.

## Items

### 1. technique: The LLM fills a PLACEHOLDER with three fenced-code options; each is extracted by regex, discarded if identical or a duplicate, and kept only if the mutated file parses with Babel.
file: `templates/template-full.hb`
> by replacing the PLACEHOLDER with a buggy code fragment that has different
> behavior than the original code fragment, which was:
file: `src/generator/MutantGenerator.ts`
>         const regExp = /```[^\n\r]*\n((?:.(?!```))*)\n```/gs;
file: `src/generator/MutantGenerator.ts`
>       parser.parse(candidateMutant, {
>         sourceType: "module",
>         plugins: ["typescript", "jsx"],
>       });

### 2. technique: LLM calls are content-addressed: a hash of model name, prompt and options keys an on-disk cache, and a replay model rebuilds a prompt-to-completion map from a recorded run so non-deterministic experiments can be re-executed.
file: `src/model/CachingModel.ts`
>     const hashKey = JSON.stringify({
>       modelName: this.model.getModelName(),
>       prompt,
>       options,
>     });
file: `src/model/ReplayModel.ts`
> /**
>  * A model that reflects the prompts and completions observed during
>  * a previous execution.
>  */
file: `README.md`
> The results of LLMorpheus are non-deterministic, so even if you run it from the same package on the same machine multiple times, it is likely that you will get different results.
