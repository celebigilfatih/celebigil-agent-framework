# Celebigil Agent Framework maintenance

- Maintain the project-scoped definitions in `.codex/agents/` and `.agents/skills/`. Keep installed instructions in English and user-facing explanations in Turkish.
- Check current OpenAI documentation before changing Codex fields or discovery paths. Update docs, the validation inventory and matching evals together.
- Keep distribution local and reversible. Exercise installation only in disposable test directories unless a target is explicitly requested. Preserve unrelated instructions, local edits, backups and secrets.
- Run `./scripts/validate.sh` before delivery. Report untested platforms and distinguish structural checks from model evaluations.
- Apply the Definition of Done in `standards/testing.md`. Map every criterion to evidence and end each task with exactly one status from that guide. Never mark an unverified feature as verified.
- Support the decision with observed facts. Put the exact uppercase status alone on the last line without any formatting.
- Obtain explicit authorization before committing, pushing or deploying.
