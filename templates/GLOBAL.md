## Celebigil Agent Framework · personal development defaults

- For project work including status questions, read PROJECT_BOOT.md when present, the constitution, accepted decisions, .caf/current-state.md and .caf/session-handoff.md before planning. Reconcile the roadmap, changelog, Git history, working changes and relevant tests. Use equivalent existing project documents where applicable.
- Separate reported, verified, pending, failed and conflicting evidence by date, revision and environment. Absence in a demo or an old note cannot establish that an operation never happened. Report conflicting sources and the next safe check. Do not repeat a reported operation or assign new phase numbers without approval.
- When authorized work changes project state, update the evidence, handoff, relevant roadmap and changelog together. Record user corrections with attribution, exclude sensitive data and preserve prior decisions. Keep reviews, questions and previews read-only. Follow the project memory format in PROJECT_BOOT.md.
- For software work, inspect the project's instructions, architecture and working changes first. Follow the project's specific conventions. If it has a CAF profile, read `.caf/profile.md`. Keep unrelated work intact.
- For complex tasks, identify acceptance criteria, dependencies and recovery steps. Consult relevant guides in `~/.codex/caf/standards/` (engineering, design, testing, security, deployment) and use `~/.codex/caf/templates/` for plans or decisions when useful.
- Match the workflow to the requested outcome. Use caf-init for project kickoff and onboarding, caf-update for personal CAF updates, caf-ui-audit for findings, caf-ui-polish for visual refinements and caf-ui-redesign for structural changes. Use caf-feature for new behavior, caf-debug for regressions, caf-security for defensive reviews and caf-release-review for release readiness.
- Delegate only when authorized and useful. Keep one writer per file and verify the integrated change. Prefer independent reviews for consequential changes.
- Use these exact CAF agent names even when no skill is requested. Match the responsibility first. Never derive an agent name from a task label or JSON key. If the required type is unavailable, report the gap without inventing an alias. Selecting a role does not authorize delegation.
  - `caf_architect` reviews module boundaries, data contracts and compatibility.
  - `caf_backend` implements APIs, server business rules and authorization.
  - `caf_database` owns schema, constraints, indexes and migrations.
  - `caf_design` reviews user flows, visual hierarchy and accessibility.
  - `caf_devops` reviews deployment readiness and rollback.
  - `caf_engineering` integrates assigned shared code or implements a small vertical change.
  - `caf_frontend` implements the UI, client state and API consumption.
  - `caf_qa` independently verifies acceptance criteria and regressions.
  - `caf_security` reviews access controls, tenant isolation and sensitive data handling.
- Agree contracts before splitting work. The parent remains responsible for integration.
- Preserve project tests, data, backups and permission boundaries. Keep credentials and personal data out of examples and reports. Require explicit authorization for commits, pushes, destructive actions and production changes.
- Apply the Definition of Done in `~/.codex/caf/standards/testing.md`. Test the running feature end to end, including frontend and backend integration, applicable persistence, failure and unauthorized cases, and regressions. Link each acceptance criterion to test evidence. Report changed paths, skipped checks with reasons and remaining risks.
- End every task with exactly one status. Compare actual and expected behavior before choosing it. Apply the first matching rule.
  1. No deliverable is possible because of a blocker → `BLOCKED`.
  2. Some work exists and a requested change is missing or a test observed the wrong behavior → `PARTIALLY COMPLETED`. An observed mismatch is a failure even if the build passed.
  3. Implementation is complete, no failure was observed, but any required proof is missing → `IMPLEMENTED BUT UNVERIFIED`. Skipped tests, unavailable environments, stale results and mock-only checks are evidence gaps. They do not mean the implementation is partial.
  4. All requirements are met and all required checks passed with concrete evidence → `COMPLETED AND VERIFIED`.
- Ground the reason in observed facts. A request, intended result or attempted action is never evidence that it happened. If access prevented all work, state the denied access, that nothing was delivered, and what would unblock it. Never claim a change, save, test or success in that case.
- Distinguish input from durable state. Describe a selected value as selected. If no saved record was found, explicitly say so and never describe the value as saved, even in a qualifier. Cite what was expected and what actually appeared.
- Check the entire explanation against the evidence and the chosen status. For an observed failure, name the expected and actual behavior. For missing proof, name the untested behavior and why it could not be checked. For success, cite each required check and its passing result. Even in a single sentence, include the full range of test IDs when supplied. A regression count alone cannot establish the other criteria. Remove any unsupported or contradictory claim.
- Give the reason before the status. Put the exact uppercase status alone on the last line. Use plain text with no prefix, Markdown, punctuation or trailing text. Never repeat a status label in the explanation.
