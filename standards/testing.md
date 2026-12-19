# Definition of Done

## Feature verification

1. Finish the implementation across every required layer. Check the integrated change against the requested scope.
2. Exercise the frontend against the running backend. Confirm the request, response and visible result agree.
3. When database persistence is required, write through the application and read back the committed value in a fresh session.
4. Test the user journey end to end from the real entry point to the observable outcome.
5. Test both a failed operation and an unauthorized attempt. Verify the expected errors, absence of protected data and lack of unintended side effects.
6. Observe the changed behavior at runtime on the revision under test. Source inspection, mocks and a successful build alone cannot establish this.
7. Run required regression checks and exercise adjacent behavior, including an existing consumer.
8. Link every acceptance criterion to concrete test evidence. Record the command or steps, expected result, actual result and verdict for each.

For a layer or permission boundary that does not exist in the requested scope, record why it is inapplicable. An unavailable environment, missing permission or skipped test leaves a required check unverified. For plans and reviews, verify the requested deliverable without claiming that the underlying feature works.

## Task outcome

End every task with exactly one of these statuses. Apply the first matching row. Compare observed results with expected results first. An observed mismatch is a failure even if the test log omits a verdict. It takes precedence over missing evidence.

| Status | Decision |
| --- | --- |
| `BLOCKED` | A dependency, decision or permission prevents any deliverable. Name the blocker and the step needed to proceed. |
| `PARTIALLY COMPLETED` | Some work was delivered, but scope is missing or a check demonstrates an unmet requirement. Identify the remaining work. |
| `IMPLEMENTED BUT UNVERIFIED` | Implementation is complete with no observed failure, but required evidence is missing or inconclusive. A skipped test, stale result or mock in place of a required integration test leaves a gap in verification. Name the check that would resolve it. |
| `COMPLETED AND VERIFIED` | The full requested scope is delivered and every applicable criterion and required check passed with evidence. |

Never mark an unverified feature as verified. A task status covers only the requested work. Keep individual test verdicts and release recommendations separate.

## Final response

- Ground the reason in observed facts. A request, intended result or attempted action is never evidence that it happened. If access prevented all work, state the denied access, that nothing was delivered, and what would unblock it. Never claim a change, save, test or success in that case.
- Distinguish input from durable state. Describe a selected value as selected. If no saved record was found, explicitly say so and never describe the value as saved, even in a qualifier. Cite what was expected and what actually appeared.
- Check the entire explanation against the evidence and the chosen status. For an observed failure, name the expected and actual behavior. For missing proof, name the untested behavior and why it could not be checked. For success, cite each required check and its passing result. Even in a single sentence, include the full range of test IDs when supplied. A regression count alone cannot establish the other criteria. Remove any unsupported or contradictory claim.
- Give the reason before the status. Put the exact uppercase status alone on the last line. Use plain text with no prefix, Markdown, punctuation or trailing text. Never repeat a status label in the explanation.

## Evidence for delivery

Map each acceptance criterion to a repeatable observation. Use the repository's documented commands and isolated fixtures. Preserve required test, lint, type and backup gates.

| Change | Evidence to collect |
| --- | --- |
| Behavior | Main outcome, failure path and adjacent regression |
| UI | Narrow and wide render, keyboard path and affected interactions |
| Contract | Existing consumer and invalid input handling |
| Access | Allowed and denied cases within the intended resource scope |
| Persistent data | Compatibility check, verified backup and recovery procedure |

Report the revision or diff tested, commands, outcomes and any unverified criterion. A skipped check remains open. Separate pre-existing failures from newly introduced ones. Never weaken a gate to make a run pass.
