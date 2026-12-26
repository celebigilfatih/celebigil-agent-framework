---
name: caf-update
description: "Check or upgrade an existing personal Celebigil Agent Framework installation from stable GitHub releases, or manage its optional six-hour schedule. Excludes project sync, dependencies and Codex upgrades."
---

# Update personal CAF

## Automatic delegation

When the user selects this skill or invokes $caf-update for a concrete task, the parent must spawn the following CAF subagents without a separate request. Skip delegation for implicit matches, quoted examples, questions about the skill, user opt-outs or higher-priority restrictions. Subagents must not delegate further.

Spawn `caf_devops` to review the intended operation and recovery checks read-only using sanitized facts. Only the parent may run the verified updater. Keep checks, installation and scheduling separate. Never share private configuration or delegate a mutation.

Respect scope and permissions. Agree contracts and assign one writer per file before splitting work. Give each agent its role name, task and limits. Wait for results before dependent steps. The parent integrates and reports actual contributions. If a role is unavailable or fails, disclose the gap, continue safe work and never claim an unperformed check.

## Workflow

Use the installed updater at `~/.codex/caf/update.py` with Python 3.11+ and `-I -B -X utf8`. Confirm the standard personal Codex home and compare the updater's SHA-256 with its entry in `~/.codex/caf/manifest.json` before running it. On native Windows verify the adjacent `caf_windows.py` the same way and use the Windows user profile, not a WSL home. If absent or modified, report the need for a verified manual installation. Never execute a script from an unrelated project.

- For status use `status`. For a release check run `check`. A check alone authorizes no writes.
- For a requested update run `check` first. If the same-major candidate passes and installation was requested, run `apply` and verify the resulting version with `status`. Respect the updater's release, CI, backup and local conflict checks. Never substitute a pull from main or force an overwrite.
- Only on an explicit scheduling request run `enable` or `disable`, then verify `status`. Keep login scheduling independent from a one-time update. Never authorize a major upgrade, a restore, or a change to project copies implicitly.

On Windows use the same Python installation that registered the per-user Task Scheduler entry. Preserve conflicting tasks. Do not request elevation, store passwords or switch accounts.

Report the installed and candidate versions, action taken, backup location if changed, schedule and any checks still open. On failure preserve local edits, distinguish deferred network checks from conflicts, and report recovery evidence. Never display credentials, private settings or raw session text.
