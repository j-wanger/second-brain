---
repo: OpenHands__extensions
lens: coverage
---
## Items

### technique: OpenHands' PR-review action randomly picks one model from a comma-separated list for each review and, when Laminar observability is enabled, logs the selected model for comparison
file: `plugins/pr-review/README.md`
> ## A/B Testing Multiple Models
>
> Test different LLM models by providing a comma-separated list:
>
> ```yaml
> llm-model: 'anthropic/claude-sonnet-4-5-20250929,openai/gpt-4o,anthropic/claude-3-5-haiku-20241022'
> ```
>
> One model is randomly selected for each review. When Laminar observability is enabled, the selected model is logged for comparison.
file: `plugins/pr-review/action.yml`
>               # Select one model randomly from the comma-separated list
>               MODELS_LIST="$LLM_MODEL_INPUT"
>               IFS=',' read -ra MODELS <<< "$MODELS_LIST"
>               SELECTED_MODEL="${MODELS[$RANDOM % ${#MODELS[@]}]}"
decision: evaluation/10 (mechanism): Randomizes treatment within real use and measures by what people do, not by what they say. This is the randomize-and-measure rule applied to deployed traffic.
