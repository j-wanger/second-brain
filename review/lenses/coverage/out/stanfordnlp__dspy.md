---
repo: stanfordnlp__dspy
lens: coverage
---
## Items

### instance: DSPy's optimizer guide says most teams start prompt-only and fine-tune only when that plateaus. It says fine-tuning's marginal lift over GEPA or MIPROv2 is usually small and sometimes negative, at much larger cost, and calls it the last lever (unmeasured)
file: `docs/docs/diving-deeper/choosing-an-optimizer.md`
> ### 8. Most teams start prompt-only and graduate to finetune only when prompt-only plateaus
>
> Prompt-only optimization costs LM tokens. Finetune costs LM tokens plus training compute plus deployment of new weights. The marginal lift of finetune over GEPA or MIPROv2 is usually small and sometimes negative, while the marginal cost is much larger. Treat finetune as the last lever, not the first.
decision: improving-the-harness/2 (supports): Backs preferring scaffold (prompt) edits, with a cost reason rather than the credit-traceability reason the Default gives.

### instance: DSPy's guide names two conditions for switching to weights. Fine-tune optimizers need a tunable model, so closed providers are prompt-only. Its cheat sheet routes to fine-tuning only when prompt-only has plateaued and the model is tunable (unmeasured)
file: `docs/docs/diving-deeper/choosing-an-optimizer.md`
> ### 6. Prompt-only optimizers work with any LM; finetune optimizers need a tunable model
>
> BootstrapFewShot, COPRO, MIPROv2, GEPA, and most others mutate prompts and demos — the LM stays untouched, so closed-source providers are fair game. `BootstrapFinetune` writes new model weights and requires an LM that exposes a fine-tuning API (a local trainer, an open-source model, or a provider like OpenAI’s fine-tuning endpoint). The split decides which optimizers are even available to you.
file: `docs/docs/diving-deeper/choosing-an-optimizer.md`
> | Prompt-only has plateaued; the model is tunable | `BootstrapFinetune` |
> | You want to combine prompt + weight tuning | `BetterTogether` |
decision: improving-the-harness/2 (condition): The decision says when to switch to weights is not in the store. This gives two conditions: a plateau and model access.

### technique: DSPy's BetterTogether alternates prompt and weight optimization in a set sequence such as 'p -> w -> p'. The guide advises it only after prompt-only and weight-only have both been tried
file: `docs/docs/diving-deeper/choosing-an-optimizer.md`
> **`dspy.BetterTogether(metric, **optimizers)`**
> A meta-optimizer that runs a sequence specified as a string like `"p -> w -> p"` — prompt optimization, then weight tuning, then prompt optimization again. The `optimizers` kwargs map letters to optimizer instances (`p=GEPA(...)`, `w=BootstrapFinetune(...)`). Defaults to `BootstrapRS` for `p` and `BootstrapFinetune` for `w`. Reach for it when prompt-only and weight-only have both been tried and you suspect they compose.
decision: improving-the-harness/2 (mechanism): Treats scaffold and weights as composable stages rather than either/or, with each stage separable, so credit stays traceable per stage.
