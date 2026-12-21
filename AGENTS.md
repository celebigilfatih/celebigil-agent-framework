# Celebigil Agent Framework maintenance

- Maintain the project-scoped definitions in `.codex/agents/` and `.agents/skills/`. Keep installed instructions in English and user-facing explanations in Turkish.
- Check current OpenAI documentation before changing Codex fields or discovery paths. Update docs, the validation inventory and matching evals together.
- Keep distribution local and reversible. Exercise installation only in disposable test directories unless a target is explicitly requested. Preserve unrelated instructions, local edits, backups and secrets.
- Run `./scripts/validate.sh` before delivery. Report untested platforms and distinguish structural checks from model evaluations.
- Apply the Definition of Done in `standards/testing.md`. Map every criterion to evidence and end each task with exactly one status from that guide. Never mark an unverified feature as verified.
- Support the decision with observed facts. Put the exact uppercase status alone on the last line without any formatting.
- Obtain explicit authorization before committing, pushing or deploying.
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
