---
name: caf-debug
description: "Diagnose unexpected behavior, intermittent failures or regressions. Implement a focused repair when requested and preserve evidence of the failure."
---

# Isolate a regression

## Automatic delegation

When the user selects this skill or invokes $caf-debug for a concrete task, the parent must spawn the following CAF subagents without a separate request. Skip delegation for implicit matches, quoted examples, questions about the skill, user opt-outs or higher-priority restrictions. Subagents must not delegate further.

Spawn `caf_qa` to reproduce the failure independently. For diagnosis only, stay read-only. For a requested fix, spawn the owner of the failing boundary: `caf_frontend` for UI, `caf_backend` for server code, `caf_database` for schema artifacts or `caf_engineering` for shared code. Reuse the QA agent to retest the integrated fix and an adjacent case.

Respect scope and permissions. Agree contracts and assign one writer per file before splitting work. Give each agent its role name, task and limits. Wait for results before dependent steps. The parent integrates and reports actual contributions. If a role is unavailable or fails, disclose the gap, continue safe work and never claim an unperformed check.

## Workflow

Capture expected versus actual behavior, minimal inputs, environment and frequency. Establish a failing check or a reliable trace. For intermittent failures record the seed, timing or ordering and attempts.

Follow the first divergence from a working case. Change one variable to discriminate between plausible causes. If reproduction is blocked, separate hypotheses from confirmed evidence and identify the missing observation.

For a requested repair, change the responsible boundary and rerun the failing check plus an adjacent case. Avoid hiding the symptom with broad catches, retries or weakened assertions. Report reproduction, cause, fix if any and before/after results.
