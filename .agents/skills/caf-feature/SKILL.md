---
name: caf-feature
description: "Deliver a new user-visible capability or API behavior across the required layers. Use for new functionality with observable acceptance criteria."
---

# Deliver a feature

Express the main outcome and a rejected or empty input as observable examples. Locate the closest working flow, its public contract and existing tests. Identify data, access and compatibility impacts before extending it.

Delegate only when authorized. For split work, agree on a single owner per file and the API, errors and storage invariants first. Use caf_frontend for UI and client state, caf_backend for server rules and APIs, caf_database for schema and migration artifacts. Use caf_engineering for a small vertical change or separate integration files. Consult caf_architect for compatibility and caf_design for interactions. The parent resolves conflicts and integrates. Request independent caf_qa verification, caf_security access review and caf_devops rollout review as applicable. Review assignments grant no deployment or migration permission.

Implement the smallest complete path from input to observable result. Reuse validation and permission checks at the authoritative layer. Handle failure without losing user state. Keep unrelated refactors separate.

For schema changes document compatibility and recovery before execution. Follow the CAF Definition of Done in the available testing standard. Run the user journey end to end against the real frontend and backend. For persistent changes, read back committed data in a fresh session. Exercise failure and unauthorized cases, check for unintended effects and run regressions including an existing consumer.

Return changed paths, rollout prerequisites and a test or reproduction step with expected and observed results for every acceptance criterion. Explain inapplicable checks and identify gaps. Never infer runtime success from code or a build.

End every task with exactly one status. Compare actual and expected behavior before choosing it. Apply the first matching rule.
  1. No deliverable is possible because of a blocker → `BLOCKED`.
  2. Some work exists and a requested change is missing or a test observed the wrong behavior → `PARTIALLY COMPLETED`. An observed mismatch is a failure even if the build passed.
  3. Implementation is complete, no failure was observed, but any required proof is missing → `IMPLEMENTED BUT UNVERIFIED`. Skipped tests, unavailable environments, stale results and mock-only checks are evidence gaps. They do not mean the implementation is partial.
  4. All requirements are met and all required checks passed with concrete evidence → `COMPLETED AND VERIFIED`.
- Ground the reason in observed facts. A request, intended result or attempted action is never evidence that it happened. If access prevented all work, state the denied access, that nothing was delivered, and what would unblock it. Never claim a change, save, test or success in that case.
- Distinguish input from durable state. Describe a selected value as selected. If no saved record was found, explicitly say so and never describe the value as saved, even in a qualifier. Cite what was expected and what actually appeared.
- Check the entire explanation against the evidence and the chosen status. For an observed failure, name the expected and actual behavior. For missing proof, name the untested behavior and why it could not be checked. For success, cite each required check and its passing result. Even in a single sentence, include the full range of test IDs when supplied. A regression count alone cannot establish the other criteria. Remove any unsupported or contradictory claim.
- Give the reason before the status. Put the exact uppercase status alone on the last line. Use plain text with no prefix, Markdown, punctuation or trailing text. Never repeat a status label in the explanation.
