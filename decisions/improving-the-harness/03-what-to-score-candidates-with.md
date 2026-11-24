---
id: improving-the-harness/3
theme: improving-the-harness
question: What to score candidates with
status: proposed
ideas:
- evaluate-some-of-what-the-filter-skips
- keep-detectors-out-of-the-objective
- search-on-denser-proxy
- select-changes-with-the-deployed-agent
loose:
- evaluate-some-of-what-the-filter-skips
---
**Default:** Score a change with the agent that will run it: its model, prompt, history handling and decoding, not a stronger model, a replay or a judge [[select-changes-with-the-deployed-agent]]. When the strict metric is too sparse to reward small changes, search on a denser one and score the strict one only at the end [[search-on-denser-proxy]]. Keep any detector of misbehaviour out of the reward and out of selection, as an alarm checked against held-out ground truth [[keep-detectors-out-of-the-objective]]. Whether the score itself is valid is evaluation's rule.
**Why:** A binary score made one search random [[binary-score-search-random]]. A detector optimized against stops seeing what it was built to catch: with a monitor in the reward, the agent kept hacking while the monitor's recall fell to near zero [[monitor-pressure-hides-hacks]].
**Changes when:** a cheaper model's results transfer. Prompts optimized with cheap rollouts transferred to a stronger model [[cheap-rollouts-strong-reflector-transfer]]. In coding training a hack classifier's penalty prevented hacking [[hack-penalty-prevented-hacking]]; when a detector can safely join the reward is open.

## History
- 2026-11-23: extracted verbatim from themes/improving-the-harness.md section 3; ideas placed by the principles dry run (review/principles/)
