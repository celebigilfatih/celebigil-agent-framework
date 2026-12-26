# Engineering

Trace a representative input through its consumers and persistence boundary. Prefer an existing extension point over a parallel abstraction. Review dependency additions for maintenance cost and compatibility.

Keep contracts backward compatible where required. For a breaking change, identify affected consumers, migration order and the point where rollback becomes unsafe. Use an ADR for decisions with durable tradeoffs.

For parallel work, record file owners and shared interfaces first. Assign independent checks separately. The integrating owner reviews the combined diff and repeats boundary tests after integration.

## Delegated delivery

Use only authorized roles needed for the change. Keep a small vertical slice with caf_engineering or split by file ownership. The parent records the contract and resolves conflicts before writing.

- caf_architect reviews compatibility. caf_design describes the interaction and accessibility criteria.
- caf_frontend owns client behavior and API consumption. caf_backend owns service rules, authorization and wire contracts. caf_database owns schema, constraints, indexes and migration artifacts. Assign shared types and generated files to one owner.
- Each owner returns changed paths, contract changes, tests with observed results, gaps and requests to other owners. The parent integrates or assigns separate integration files to caf_engineering.
- caf_security reviews access controls and tenant isolation. caf_devops reviews rollout and recovery. caf_qa independently verifies the integrated journey. Layer results alone cannot prove feature completion.

## Project memory

Read PROJECT_BOOT.md, .caf/current-state.md and .caf/session-handoff.md when present. Use the active instructions, constitution, accepted decisions, scope, roadmap, relevant architecture and changelog. Inspect Git history, working changes and applicable tests before assigning remaining work. Reuse equivalent documents and link them from the boot page. If onboarding is authorized, create missing project-owned records outside managed blocks. Include decisions, known issues, constitution, roadmap and changelog. Preserve the project's language and existing records. Never run a full install just to add memory.

Separate policy from observation. Binding requirements determine intended behavior. For actual state compare dated observations of the same environment, revision and scope. Keep user corrections as reported evidence until verified independently. A demo, an older note, missing access, code or a passing mock cannot disprove an external operation. Preserve both sides of unresolved conflicts in .caf/known-issues.md. Do not repeat an import to resolve uncertainty. Label proposed phases separately from approved milestones.

For CAF 1.7 records use one Markdown table row per topic and environment in .caf/current-state.md with six fields in order: topic, environment, status (reported, verified, pending, failed or conflict), ISO date, safe source reference and observation. Use the same full Git commit in a single <!-- CAF:revision FULL_SHA --> comment in both state and handoff, or unversioned outside Git. Record uncommitted changes separately. Never advance a baseline solely to silence a check. The marker dates the review, not every historical observation.

On a state-changing task, update affected records together. The handoff states intent, changed paths, environment, expected and observed outcomes, skipped checks, approvals, recovery and next safe action. Keep previous conclusions attributable and correct superseded statements. Re-read files and check for drift. No credentials, personal or financial data, raw logs or transcripts. Read-only questions and previews never trigger writes.
