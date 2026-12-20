---
name: diagnosing-bugs
description: Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.
---

## Scope

Diagnosis-only requests remain read-only apart from authorized temporary reproduction artifacts; implement a fix only when requested. Use available host tools and the project's existing test commands. Verify Bash before using the optional HITL template on Windows. Capture observations, not secrets; do not use production writes as a reproduction shortcut. Browser and graph instructions require live exposed tools, with targeted source fallback where unavailable.

# Diagnosing Bugs

Start with the first observable divergence between a known good case and a failure. Name two competing explanations and one observation that would separate them. Reproduce the defect at the cheapest faithful boundary. For intermittent bugs preserve the seed, order, relevant clock and failure count over a fixed number of attempts. A passing retry alone cannot establish a fix. Expand into the full investigation below when a direct check is insufficient.

When exploring the codebase, read `CONTEXT.md` (if it exists) to get a clear mental model of the relevant modules, and check ADRs in the area you're touching.

For runtime render failures, offline/cache errors, serialized payload drift,
local inference queues, Windows launch failures or remote-kit integrity errors,
read [references/runtime-boundaries.md](references/runtime-boundaries.md) when
choosing the reproduction seam. It supplies failure-specific probes, not a
replacement for the red-capable loop below. Attribution: this skill and its
optional HITL template derive from Matt Pocock's skills; see the retained LICENSE.

## Redact

Keep credentials in the environment. Redact commands, headers, logs and artifacts before sharing. When redaction removes needed evidence, use a synthetic reproduction.

## Run a discriminating check

1. Fix the input, expected behavior, environment and revision. Identify an adjacent passing case. Minimize the failure without losing its defining symptom.
2. Trace both cases to the first divergent boundary. Predict what each candidate cause would produce there. Change one variable, compare the observation and discard incompatible explanations. Treat a setup failure as a blocked experiment.
3. For a requested fix, capture a regression that fails for the original reason. Change the responsible layer and verify the original sequence, a nearby success and the relevant failure or retry. Check saved state after reload for writes.
4. Remove temporary instrumentation and run the full affected checks. State the cause, evidence, change and residual uncertainty. If unresolved, preserve the smallest reproduction and say what observation would settle the dispute.

For difficult cases open only the relevant [investigation phase](references/investigation.md) for feedback loops, nondeterminism, minimization, instrumentation or cleanup.
