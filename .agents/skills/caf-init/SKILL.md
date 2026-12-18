---
name: caf-init
description: "Start a new project or onboard an existing repository to CAF. Prepare project instructions, a local profile, architecture and a phased roadmap before implementation. Use for project kickoff, not routine features or CAF installation."
---

# Start a CAF project

Work in the requested project root. For a preview, assessment or chat-only plan, return proposed content without writing files. The default kickoff prepares documentation only. Leave scaffolding, dependency installation, Git initialization, application code and deployment for a separately requested step.

## Establish the project

Read applicable instructions, working changes, README, manifests, tests and CI where present. Check which CAF agents, skills, standards and templates are actually available. Do not install CAF or change global settings. Use the brief for an empty directory. Ask only for missing decisions that block a useful plan, such as the intended user and first outcome when neither can be inferred. Separate observed facts, user choices, proposals and open questions.

## Prepare durable guidance

Reuse existing project conventions and equivalent planning documents. In a new project prepare the following files.

- `AGENTS.md` — Keep durable development rules concise. Point to the profile and plan. Record verified commands, verification expectations, data and approval boundaries. Use the active nonempty `AGENTS.override.md` instead when present. Preserve local instructions and keep additions outside installer-managed `<!-- CAF:BEGIN -->` and `<!-- CAF:END -->` markers. Never create installer markers.
- `.caf/profile.md` — Capture purpose, users, critical workflows, domain constraints and behavior to preserve. If `.caf/manifest.json` exists, leave the installed profile and all managed files intact. Put project-specific details in the active guide outside the managed block. Never edit manifests, backups or installed templates.
- `PLANS.md` — Outline the smallest useful release, exclusions, proposed architecture, module or folder boundaries, dependencies and tradeoffs. Break delivery into testable milestones. Include a first end-to-end user action, a failure case, measurable acceptance checks and a recovery step. Suggest useful CAF roles and checks per milestone. Delegate only when authorized, with one writer per file.

Use relevant project or personal CAF standards and templates when available. Keep unknown commands and technology choices provisional. Never store credentials or personal data. Preserve local edits and completed milestones. If a destination is ambiguous, conflicting or symlinked, report the conflict and propose the affected text without overwriting it.

## Verify and hand off

Re-read the result, check references and review the diff including new files. Repeating an unchanged request should produce no duplicate sections or file changes. Report created, updated, preserved and blocked paths, assumptions, and checks performed. Finish with the first actionable task and a suitable CAF prompt. Do not claim implementation or tests that have not run.
