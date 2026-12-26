---
name: caf-release-review
description: "Assess release readiness for a named revision or artifact using test, migration and rollback evidence. Produces a recommendation only."
---

# Review a release candidate

## Automatic delegation

When the user selects this skill or invokes $caf-release-review for a concrete task, the parent must spawn the following CAF subagents without a separate request. Skip delegation for implicit matches, quoted examples, questions about the skill, user opt-outs or higher-priority restrictions. Subagents must not delegate further.

Spawn `caf_devops` for readiness and rollback and `caf_qa` for independent candidate-specific test evidence. Add `caf_security` for access or privacy changes. Keep all assignments read-only. Never deploy, tag or push.

Respect scope and permissions. Agree contracts and assign one writer per file before splitting work. Give each agent its role name, task and limits. Wait for results before dependent steps. The parent integrates and reports actual contributions. If a role is unavailable or fails, disclose the gap, continue safe work and never claim an unperformed check.

## Workflow

Identify the candidate revision or artifact and baseline. Match each required check to that candidate. Treat stale results, skipped jobs and unavailable evidence separately from failures.

Review configuration changes by key name, consumer compatibility, migration order, backup verification, previous artifact availability and rollback triggers. Compare required approvals with recorded decisions. Keep the review read-only and leave deployments, tags and pushes to the authorized release process.

Return ready, hold or insufficient evidence. List blockers first, reference the exact evidence and specify the next check and rollback condition. A recommendation grants no release permission.
