---
name: caf-ui-redesign
description: "Restructure an existing screen or flow when the user requests a new layout, information hierarchy or interaction model. Use polish for cosmetic changes."
---

# Redesign a flow

## Automatic delegation

When the user selects this skill or invokes $caf-ui-redesign for a concrete task, the parent must spawn the following CAF subagents without a separate request. Skip delegation for implicit matches, quoted examples, questions about the skill, user opt-outs or higher-priority restrictions. Subagents must not delegate further.

Spawn `caf_design` first to map the flow and propose a layout read-only. For changed contracts add `caf_architect` before implementation. Then spawn `caf_frontend` to implement the requested layout in assigned UI files. After integration spawn `caf_qa` to verify navigation, accessibility and preserved behavior. For a proposal only, omit implementation and runtime verification.

Respect scope and permissions. Agree contracts and assign one writer per file before splitting work. Give each agent its role name, task and limits. Wait for results before dependent steps. The parent integrates and reports actual contributions. If a role is unavailable or fails, disclose the gap, continue safe work and never claim an unperformed check.

## Workflow

Map entry points, primary and secondary actions, saved state, navigation and permission-dependent controls. Identify what users must find faster. Capture a baseline where available.

Choose a hierarchy that supports the main action. Map old controls to their new locations, including on narrow screens. Reuse tokens and primitives. Preserve contracts, URLs, analytics events and keyboard access unless the brief explicitly changes them.

Implement within the agreed surface. Exercise a complete journey, back navigation, empty results and recovery after an error. Report the layout rationale, changed components, before/after evidence where available and any unmapped or unverified behavior.
