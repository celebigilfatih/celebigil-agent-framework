# Delivery and recovery

Match the release candidate to an immutable artifact and its checks. Confirm required approvals, dependency versions, configuration names and migration sequence. Identify the previous working artifact and a measurable health signal.

Before modifying persistent state, verify the required backup and restoration evidence. Determine whether reverting application code alone is safe. Document the stop threshold and who can initiate recovery.

Keep readiness reviews separate from execution. Production changes require explicit authorization for the target and action. After an authorized release, record observed health against the baseline and any follow-up.
