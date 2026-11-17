---
repo: githubnext__llmorpheus
url: https://github.com/githubnext/llmorpheus
commit: 1f8adb8cac17f7c1d967c9146cb98c9c09449488
studied: 2026-11-16
files_read: [README.md, templates/SystemPrompt-MutationTestingExpert.txt, templates/template-full.hb, src/model/CachingModel.ts, src/model/ReplayModel.ts, src/generator/MutantGenerator.ts, benchmark/compareTemplates.ts]
---
LLMorpheus (archived research prototype) generates mutation-testing mutants for JavaScript/TypeScript packages by asking an LLM to fill a PLACEHOLDER in source code with buggy alternatives, then filters the suggestions mechanically.

## Items

### 1. technique: LLM output is constrained to fenced code blocks, extracted by regex, and every candidate is filtered by code: discard if identical to original, if it fails a Babel parse, or if a duplicate, with each discard counted
file: `templates/template-full.hb`
> Provide three answers as fenced code blocks containing a single line of code,
> using the following template:
file: `src/generator/MutantGenerator.ts`
>        const regExp = /```[^\n\r]*\n((?:.(?!```))*)\n```/gs;
>        let match;
> 
>        while ((match = regExp.exec(completion.text)) !== null) {
>          const substitution = match[1];
>          if (substitution === prompt.getOrig()) {
>            this.mutationStats.nrIdentical++;
file: `src/generator/MutantGenerator.ts`
>      parser.parseExpression(substitution);

### 2. technique: a caching model wrapper keys completions on a sha256 of model name, prompt and request options, and cache hits report zero tokens so cost accounting reflects only real calls
file: `src/model/CachingModel.ts`
>    const hashKey = JSON.stringify({
>       modelName: this.model.getModelName(),
>       prompt,
>       options,
>     });
> 
>     const hash = crypto.createHash("sha256").update(hashKey).digest("hex");
file: `src/model/CachingModel.ts`
>       return {
>         completions,
>         prompt_tokens: 0,
>         completion_tokens: 0,
>         total_tokens: 0,
>       };

### 3. technique: nondeterministic LLM runs are made reproducible by recording every prompt and completion to files and replaying them with a model that maps exact prompt text to the recorded completion, taking model name and temperature from the recorded summary
file: `README.md`
> The results of LLMorpheus are non-deterministic, so even if you run it from the same package on the same machine multiple times, it is likely that you will get different results.
file: `src/model/ReplayModel.ts`
>   public query(
>     prompt: string,
>     requestPostOptions?:
>       | Partial<{ max_tokens: number; temperature: number; top_p: number }>
>       | undefined
>   ): Promise<IQueryResult> {
>     const completion = this.promptToCompletionMap.get(prompt);

### 4. instance: prompt design is evaluated by ablation across template variants (with and without explanations, instructions, or a role system prompt) over a fixed set of 13 subject packages (unmeasured)
file: `benchmark/compareTemplates.ts`
> const templates = [
>   "full",
>   "onemutation",
>   "noexplanation",
>   "noinstructions",
>   "gen.system prompt",
>   "basic",
> ];
file: `README.md`
> This directory contains 5 sets of experiments on 13 subject programs using these settings, contained in subdirectories named `run354`-`run359`.
