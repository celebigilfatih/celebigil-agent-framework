---
name: caf-ui-audit
description: "Assess an existing screen or journey for usability, accessibility and design consistency when the requested result is findings only."
---

# Evaluate a journey

## Automatic delegation

When the user selects this skill or invokes $caf-ui-audit for a concrete task, the parent must spawn the following CAF subagents without a separate request. Skip delegation for implicit matches, quoted examples, questions about the skill, user opt-outs or higher-priority restrictions. Subagents must not delegate further.

Spawn `caf_design` for a read-only usability and accessibility review. Add `caf_qa` for independent reproduction when a runnable journey is available. Keep every assignment read-only.

Respect scope and permissions. Agree contracts and assign one writer per file before splitting work. Give each agent its role name, task and limits. Wait for results before dependent steps. The parent integrates and reports actual contributions. If a role is unavailable or fails, disclose the gap, continue safe work and never claim an unperformed check.

## Workflow

Identify the user's primary action and the state that signals success. Trace the route to its component, shared primitives and design tokens. Leave files unchanged.

Follow one realistic path at narrow and wide widths where possible. Check reading order, keyboard focus, long localized text and action visibility during loading, empty and error states. Distinguish a shared component defect from a page-specific exception.

Rank findings by task obstruction and reach. For each, give the state or viewport, source reference, observed symptom, impact, smallest correction and a way to verify it. Label source-only observations and untested states. If no issues are supported, state the coverage.
