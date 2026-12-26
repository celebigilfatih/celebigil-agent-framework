---
name: caf-ui-polish
description: "Refine spacing, alignment, type, contrast or responsive details while retaining the approved layout, visual identity and interaction model."
---

# Refine an existing screen

## Automatic delegation

When the user selects this skill or invokes $caf-ui-polish for a concrete task, the parent must spawn the following CAF subagents without a separate request. Skip delegation for implicit matches, quoted examples, questions about the skill, user opt-outs or higher-priority restrictions. Subagents must not delegate further.

Spawn `caf_design` first for read-only comparison and measurable criteria. Then spawn `caf_frontend` to implement the requested refinement in assigned UI files. After integration spawn `caf_qa` for independent responsive and regression checks. For advice only, stop after design.

Respect scope and permissions. Agree contracts and assign one writer per file before splitting work. Give each agent its role name, task and limits. Wait for results before dependent steps. The parent integrates and reports actual contributions. If a role is unavailable or fails, disclose the gap, continue safe work and never claim an unperformed check.

## Workflow

Compare the problem area with a nearby approved component. Identify whether a local override, token choice or content length causes the discrepancy. Inspect computed styles when available.

Prefer a scoped token or component adjustment. Check consumers before editing shared styles. Preserve information order, routes, control labels, behavior and data bindings. Keep structural redesign outside the change.

Compare the same content before and after at narrow and wide widths. Check long labels, focus rings, overflow and adjacent components. Report the exact adjustment, affected paths and visual checks actually performed.
