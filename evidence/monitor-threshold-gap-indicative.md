---
name: An action monitor's benign and malicious scores left a gap for the threshold
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On a 0-10 action monitor, 570 benign actions scored at most 4 and known-malicious ones at least 7; a later prompt put 1000 benign actions at most 3 and 133 malicious at least 7 (10/10 caught).

## Sources
- sources/repos/METR__inspect-agents.md: action_monitor.py comments; the two classes were scored by different models, the margin is inside run-to-run noise, and the authors call the gap indicative, to be re-checked per prompt or model

## History
- 2026-11-17 b98: created from the METR inspect-agents repo study
