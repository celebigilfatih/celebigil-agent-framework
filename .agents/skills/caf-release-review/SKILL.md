---
name: caf-release-review
description: "Assess release readiness for a named revision or artifact using test, migration and rollback evidence. Produces a recommendation only."
---

# Review a release candidate

Identify the candidate revision or artifact and baseline. Match each required check to that candidate. Treat stale results, skipped jobs and unavailable evidence separately from failures.

Review configuration changes by key name, consumer compatibility, migration order, backup verification, previous artifact availability and rollback triggers. Compare required approvals with recorded decisions. Keep the review read-only and leave deployments, tags and pushes to the authorized release process.

Return ready, hold or insufficient evidence. List blockers first, reference the exact evidence and specify the next check and rollback condition. A recommendation grants no release permission.
