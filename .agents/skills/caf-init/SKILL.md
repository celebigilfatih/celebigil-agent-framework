---
name: caf-init
description: "Start a new project or onboard an existing repository to CAF. Prepare project instructions, a local profile, architecture and a phased roadmap before implementation. Use for project kickoff, not routine features or CAF installation."
---

# Start a CAF project

## Automatic delegation

When the user selects this skill or invokes $caf-init for a concrete task, the parent must spawn the following CAF subagents without a separate request. Skip delegation for implicit matches, quoted examples, questions about the skill, user opt-outs or higher-priority restrictions. Subagents must not delegate further.

Spawn `caf_architect` for a read-only assessment of boundaries, milestones and tradeoffs. For rollout constraints add `caf_devops` read-only. The parent alone prepares the requested plan or documentation. Keep previews read-only.

Respect scope and permissions. Agree contracts and assign one writer per file before splitting work. Give each agent its role name, task and limits. Wait for results before dependent steps. The parent integrates and reports actual contributions. If a role is unavailable or fails, disclose the gap, continue safe work and never claim an unperformed check.

## Workflow

Work in the requested project root. For a preview, assessment or chat-only plan, return proposed content without writing files. The default kickoff prepares documentation only. Leave scaffolding, dependency installation, Git initialization, application code and deployment for a separately requested step.

## Establish the project

Read applicable instructions, working changes, README, manifests, tests and CI where present. Check which CAF agents, skills, standards and templates are actually available. Do not install CAF or change global settings. Use the brief for an empty directory. Ask only for missing decisions that block a useful plan, such as the intended user and first outcome when neither can be inferred. Separate observed facts, user choices, proposals and open questions.

## Prepare durable guidance

Reuse existing project conventions and equivalent planning documents. In a new project prepare the following files.

- `AGENTS.md` — Keep durable development rules concise. Point to the profile and plan. Record verified commands, verification expectations, data and approval boundaries. Use the active nonempty `AGENTS.override.md` instead when present. Preserve local instructions and keep additions outside installer-managed `<!-- CAF:BEGIN -->` and `<!-- CAF:END -->` markers. Never create installer markers.
- `.caf/profile.md` — Capture purpose, users, critical workflows, domain constraints and behavior to preserve. If `.caf/manifest.json` exists, leave the installed profile and all managed files intact. Put project-specific details in the active guide outside the managed block. Never edit manifests, backups or installed templates.
- `PLANS.md` — Outline the smallest useful release, exclusions, proposed architecture, module or folder boundaries, dependencies and tradeoffs. Break delivery into testable milestones. Include a first end-to-end user action, a failure case, measurable acceptance checks and a recovery step. Suggest useful CAF roles and checks per milestone. Delegate only when authorized, with one writer per file.

Use relevant project or personal CAF standards and templates when available. Keep unknown commands and technology choices provisional. Never store credentials or personal data. Preserve local edits and completed milestones. If a destination is ambiguous, conflicting or symlinked, report the conflict and propose the affected text without overwriting it.

## Project memory

Read PROJECT_BOOT.md, .caf/current-state.md and .caf/session-handoff.md when present. Use the active instructions, constitution, accepted decisions, scope, roadmap, relevant architecture and changelog. Inspect Git history, working changes and applicable tests before assigning remaining work. Reuse equivalent documents and link them from the boot page. If onboarding is authorized, create missing project-owned records outside managed blocks. Include decisions, known issues, constitution, roadmap and changelog. Preserve the project's language and existing records. Never run a full install just to add memory.

Separate policy from observation. Binding requirements determine intended behavior. For actual state compare dated observations of the same environment, revision and scope. Keep user corrections as reported evidence until verified independently. A demo, an older note, missing access, code or a passing mock cannot disprove an external operation. Preserve both sides of unresolved conflicts in .caf/known-issues.md. Do not repeat an import to resolve uncertainty. Label proposed phases separately from approved milestones.

For CAF 1.7 records use one Markdown table row per topic and environment in .caf/current-state.md with six fields in order: topic, environment, status (reported, verified, pending, failed or conflict), ISO date, safe source reference and observation. Use the same full Git commit in a single <!-- CAF:revision FULL_SHA --> comment in both state and handoff, or unversioned outside Git. Record uncommitted changes separately. Never advance a baseline solely to silence a check. The marker dates the review, not every historical observation.

On a state-changing task, update affected records together. The handoff states intent, changed paths, environment, expected and observed outcomes, skipped checks, approvals, recovery and next safe action. Keep previous conclusions attributable and correct superseded statements. Re-read files and check for drift. No credentials, personal or financial data, raw logs or transcripts. Read-only questions and previews never trigger writes.

## Verify and hand off

Re-read the result, check references and review the diff including new files. Repeating an unchanged request should produce no duplicate sections or file changes. Report created, updated, preserved and blocked paths, assumptions, and checks performed. Finish with the first actionable task and a suitable CAF prompt. Do not claim implementation or tests that have not run.
