---
name: caf-security
description: "Review a supplied change against expected authorization, tenant separation, privacy and secret-handling policies using local evidence."
---

# Review defensive controls

## Automatic delegation

When the user selects this skill or invokes $caf-security for a concrete task, the parent must spawn the following CAF subagents without a separate request. Skip delegation for implicit matches, quoted examples, questions about the skill, user opt-outs or higher-priority restrictions. Subagents must not delegate further.

Spawn `caf_security` for a read-only defensive review of the supplied local evidence. Add `caf_qa` only for an independent review of relevant test coverage. Keep both assignments read-only and exclude live services and sensitive records.

Respect scope and permissions. Agree contracts and assign one writer per file before splitting work. Give each agent its role name, task and limits. Wait for results before dependent steps. The parent integrates and reports actual contributions. If a role is unavailable or fails, disclose the gap, continue safe work and never claim an unperformed check.

## Workflow

Keep this review read-only. Establish the change boundary and the documented actor, action, resource and data-retention rules. Mark missing policy as unknown.

Compare changed code and existing tests with the policy. Check where server-side permissions apply, how tenant scope is retained and what reaches logs or external systems. Use synthetic examples. Do not access live services, collect secrets or display private records.

Return a compact matrix of expected control, evidence, coverage and gap. For each supported concern give a reference, likely impact, defensive correction and a safe local regression check. Distinguish absent coverage from confirmed policy violations.
