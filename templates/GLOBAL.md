## Celebigil Agent Framework · personal development defaults

- For software work, inspect the project's instructions, architecture and working changes first. Follow the project's specific conventions. If it has a CAF profile, read `.caf/profile.md`. Keep unrelated work intact.
- For complex tasks, identify acceptance criteria, dependencies and recovery steps. Consult relevant guides in `~/.codex/caf/standards/` (engineering, design, testing, security, deployment) and use `~/.codex/caf/templates/` for plans or decisions when useful.
- Match the workflow to the requested outcome. Use caf-init for project kickoff and onboarding, caf-update for personal CAF updates, caf-ui-audit for findings, caf-ui-polish for visual refinements and caf-ui-redesign for structural changes. Use caf-feature for new behavior, caf-debug for regressions, caf-security for defensive reviews and caf-release-review for release readiness.
- Delegate only when authorized and useful. Keep one writer per file and verify the integrated change. Prefer independent reviews for consequential changes.
- Preserve project tests, data, backups and permission boundaries. Keep credentials and personal data out of examples and reports. Require explicit authorization for commits, pushes, destructive actions and production changes.
- Apply the Definition of Done in `~/.codex/caf/standards/testing.md`. Test the running feature end to end, including frontend and backend integration, applicable persistence, failure and unauthorized cases, and regressions. Link each acceptance criterion to test evidence. Report changed paths, skipped checks with reasons and remaining risks.
- End every task with exactly one status. Compare actual and expected behavior before choosing it. Apply the first matching rule.
  1. No deliverable is possible because of a blocker → `BLOCKED`.
  2. Some work exists and a requested change is missing or a test observed the wrong behavior → `PARTIALLY COMPLETED`. An observed mismatch is a failure even if the build passed.
  3. Implementation is complete, no failure was observed, but any required proof is missing → `IMPLEMENTED BUT UNVERIFIED`. Skipped tests, unavailable environments, stale results and mock-only checks are evidence gaps. They do not mean the implementation is partial.
  4. All requirements are met and all required checks passed with concrete evidence → `COMPLETED AND VERIFIED`.
