---
id: agent-boundaries/2
theme: agent-boundaries
question: How does the agent use a secret without holding its value?
principle: Keep secret values out of the agent's context, environment and transcripts, letting a host-side proxy or broker insert them for allowed destinations, rather than relying on redaction or instructions.
check: 'Seed a canary secret and search for it, and for each real secret value, in the agent''s environment variables, loaded context, transcripts, tool logs and guard or scanner output; list every party with plaintext access to model traffic; send a request carrying the secret placeholder to an unlisted host. Met: no value appears anywhere, the proxy or broker inserts the secret only for allowed hosts (the unlisted host receives the placeholder or is blocked), and every intermediary on model traffic is named as a trusted party. Partial: the value sits in the agent''s environment or a config file it can read, but no transcript or log contains it. Gap: any value appears in context, a transcript or a log, a guard prints it, or the unlisted host receives the real value.'
status: proposed
ideas:
- keep-private-values-out-of-context
- model-traffic-intermediary-is-a-party
loose: []
from:
- agent-boundaries/2
audit: passes
---
**Default:** Keep secret values out of the agent's context, environment and transcripts, letting a host-side proxy or broker insert them for allowed destinations, rather than relying on redaction or instructions. Guards and scanners print fixed messages naming the token, never the matched value. A proxy stops the agent reading the key, not using it in-session or an upstream echoing it back. Any intermediary with plaintext access to model traffic (API router, TLS-terminating proxy) counts inside the trust boundary, not as transport.
**Why:** A private value in context surfaced in commit metadata and request headers with no attacker, and scanners that print matches copied secrets into transcripts and CI logs. Redaction is a check, not a boundary: split or encoded keys pass an exit scan, and seeded redaction still leaked most labelled value types.
**Changes when:** The task requires the agent itself to compose a request containing the secret and no host-side substitution fits: the value is then in reach, so remove its outbound channel or its untrusted input instead ([decision: "How is untrusted input kept from steering consequential actions?"]).

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
