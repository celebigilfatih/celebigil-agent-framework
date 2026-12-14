# Evidence for delivery

Map each acceptance criterion to a repeatable observation. Use the repository's documented commands and isolated fixtures. Preserve required test, lint, type and backup gates.

| Change | Evidence to collect |
| --- | --- |
| Behavior | Main outcome, failure path and adjacent regression |
| UI | Narrow and wide render, keyboard path and affected interactions |
| Contract | Existing consumer and invalid input handling |
| Access | Allowed and denied cases within the intended resource scope |
| Persistent data | Compatibility check, verified backup and recovery procedure |

Report the revision or diff tested, commands, outcomes and any unverified criterion. A skipped check remains open. Separate pre-existing failures from newly introduced ones. Never weaken a gate to make a run pass.
