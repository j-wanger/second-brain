---
name: Pinning agents' KV cache across tool calls with an expected-benefit TTL improved average job completion time in the authors' serving tests
kind: finding
attached_to:
  - {to: kv-pin-ttl-by-expected-benefit, as: evidence+}
---
A scheduler that keeps an agent's KV cache across tool calls for an expected-benefit TTL improved average job completion times by over 8x in its headline setting while improving throughput; gains varied (up to 2x in one Llama-3.1-8B setting).

## Sources
- sources/web/arxiv-2511-02230.md: Llama-3.1 8B/70B, Gemma-3 12B and GLM-4.5 on SWE-Bench, BFCL and OpenHands; the over-8x headline varies by setting (the note's limits report up to 2x in one section for Llama-3.1-8B); tool durations are long-tailed (slowest 10% of fetch_url calls held 52.5% of the delay)

## History
- 2026-11-24 b184: created; evidence+ on the technique kv-pin-ttl-by-expected-benefit (how well it worked)
- 2026-11-24 f-b184: verifier b184: statement now says the over-8x gain is the headline setting and varied by setting, as the note's limits say
