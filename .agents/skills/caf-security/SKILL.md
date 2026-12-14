---
name: caf-security
description: "Review a supplied change against expected authorization, tenant separation, privacy and secret-handling policies using local evidence."
---

# Review defensive controls

Keep this review read-only. Establish the change boundary and the documented actor, action, resource and data-retention rules. Mark missing policy as unknown.

Compare changed code and existing tests with the policy. Check where server-side permissions apply, how tenant scope is retained and what reaches logs or external systems. Use synthetic examples. Do not access live services, collect secrets or display private records.

Return a compact matrix of expected control, evidence, coverage and gap. For each supported concern give a reference, likely impact, defensive correction and a safe local regression check. Distinguish absent coverage from confirmed policy violations.
