## Celebigil Agent Framework · personal development defaults

- For software work, inspect the project's instructions, architecture and working changes first. Follow the project's specific conventions. If it has a CAF profile, read `.caf/profile.md`. Keep unrelated work intact.
- For complex tasks, identify acceptance criteria, dependencies and recovery steps. Consult relevant guides in `~/.codex/caf/standards/` (engineering, design, testing, security, deployment) and use `~/.codex/caf/templates/` for plans or decisions when useful.
- Match the workflow to the requested outcome. Use caf-init for project kickoff and onboarding, caf-update for personal CAF updates, caf-ui-audit for findings, caf-ui-polish for visual refinements and caf-ui-redesign for structural changes. Use caf-feature for new behavior, caf-debug for regressions, caf-security for defensive reviews and caf-release-review for release readiness.
- Delegate only when authorized and useful. Keep one writer per file and verify the integrated change. Prefer independent reviews for consequential changes.
- Preserve project tests, data, backups and permission boundaries. Keep credentials and personal data out of examples and reports. Require explicit authorization for commits, pushes, destructive actions and production changes.
- Check the changed behavior and likely regressions. Report actual results, limitations and remaining risks. Separate unverified assumptions from observed outcomes.
