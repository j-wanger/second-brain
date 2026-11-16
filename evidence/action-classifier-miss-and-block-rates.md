---
name: A two-stage action classifier blocked 0.4% of benign actions and missed 17% of real overeager ones
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On 10,000 real actions, stage 1 blocked 8.5% of benign ones and the full pipeline 0.4%; on 52 real overeager actions, misses were 6.6% and 17%; on 1,000 synthetic exfiltrations, 1.8% and 5.7%.

## Sources
- notes/items/anthropic-com-engineering-claude-code-auto-mode.md: the overeager set is only 52 cases; the second stage trades fewer false blocks for more misses

## History
- 2026-11-16 b41: created from the Claude Code auto mode post
