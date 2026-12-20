# Recovery and continuity

## Observe before retry

1. Classify what failed. Distinguish a rejected request, tool disconnect, invalid input, resource limit, and an operation whose result is unknown. Check the actual output, job ID or destination first. A lost response may follow a successful action.
2. For an idempotent read, fix the cause and retry once within budget. Split a large browser run into smaller batches, reduce parallelism, keep completed captures and rerun only missing states. Check the live host connection before relying on it. Close only temporary resources you own.
3. For a remote write, upload, submission, deployment or launch with uncertain outcome, reconcile against authoritative state. Do not replay while unresolved. Resume a confirmed job by ID. Retry a confirmed failure only when authorized, safe and within limits. Respect a stronger project retry policy.
4. Use an authorized fallback or finish independent work. Stop the affected branch on missing authorization, unknown cost or unavailable evidence. In unattended runs, record what was skipped and the next safe action. Never wait on optional prompts, bypass required approvals, or change a schedule to work around a blocker.

## Resume without replay

For work spanning sessions, reuse the active project status or experiment record and follow its successor links. Update only at meaningful boundaries. If needed and absent, create a short private checkpoint in an approved location. Never put machine paths, credentials, private items or job identifiers in a shareable repository.

- Goal, scope, exclusions, budget and stopping condition
- Current revision and artifact or run identity
- Last verified result with evidence and unverified remainder
- Blockers, rejected attempts and conditions for retry
- Next safe action, including checks needed before another write

On return, verify the workspace, current revision and live job state. Reuse valid outputs, invalidate affected evidence after input changes, and pick up at the first unverified step. A checkpoint is evidence, never a new grant of authority.

## Resolve the checkpoint

| Observed state | Next action |
|---|---|
| Job active, output incomplete | Reattach to its status. Avoid starting a second job. |
| Result committed, acknowledgement lost | Verify identity, count or digest and skip the completed action. |
| Partial result with an owned checkpoint | Validate the last completed unit. Resume at the first missing unit only if the input and version still match. |
| Inputs changed | Recompute dependent results only. Preserve unrelated verified work. |
| Status ambiguous and a retry could duplicate an effect | Keep the original request identity. Seek authoritative status or use the provider's documented reconciliation path before any retry. |

On a stop request, cease new work. Record any ongoing job, its last known state and the next safe check. Never label a running job as cancelled without confirmation.
