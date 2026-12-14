---
name: caf-debug
description: "Diagnose unexpected behavior, intermittent failures or regressions. Implement a focused repair when requested and preserve evidence of the failure."
---

# Isolate a regression

Capture expected versus actual behavior, minimal inputs, environment and frequency. Establish a failing check or a reliable trace. For intermittent failures record the seed, timing or ordering and attempts.

Follow the first divergence from a working case. Change one variable to discriminate between plausible causes. If reproduction is blocked, separate hypotheses from confirmed evidence and identify the missing observation.

For a requested repair, change the responsible boundary and rerun the failing check plus an adjacent case. Avoid hiding the symptom with broad catches, retries or weakened assertions. Report reproduction, cause, fix if any and before/after results.
