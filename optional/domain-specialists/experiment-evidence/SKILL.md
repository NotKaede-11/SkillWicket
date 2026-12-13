---
name: experiment-evidence
description: Prepare and interpret reproducible software experiments, especially paired chess-engine tests and remote compute kits. Use to freeze comparison inputs, separate correctness from performance evidence and preserve recoverable results.
---

# Experiment evidence

State the hypothesis and freeze its comparison before running work. Distinguish
a correctness fix, speed hypothesis, strength hypothesis and compatibility
change; one result does not prove all four.

Record candidate/control source revisions and binary hashes, data/network
identities, build flags, runner version and relevant runtime settings. For engine
matches include opening provenance, pairing, time control, threads, hash,
concurrency and predeclared statistical hypotheses/stopping rules. Avoid
bundling independent mechanisms solely to obtain one noisy combined score.

## Gate expensive work with a pilot

Keep a test kit, its manifest and bootstrap on one representation: hash archives
if archives are supplied, or hash the expanded files if extraction changes the
layout. Verify what the remote environment actually receives. Do not bypass
an integrity failure to make a run proceed.

Run a small pilot that verifies asset identities, launch, representative work,
output writing and recovery-archive creation. In a queue or notebook, persist
results beyond ephemeral working storage. Resume only from verified compatible
artifacts; changed inputs/settings define a new experiment.

## Label the conclusion

| Evidence | What it establishes |
| --- | --- |
| Local regression/parity checks | Tested correctness or compatibility cases |
| Short pilot or partial score | A working setup or an early observation |
| User development decision | A chosen baseline or rejection, with its stated reason |
| Verified terminal statistical result | The declared test's conclusion under its conditions |
| Release acceptance | Completion of the separate packaging/compatibility gates |

Record W/L/D, counts, LLR, configured boundaries, native status, stop reason,
abnormal outcomes and the user's decision separately. Reconcile counts and
identify excerpts versus full logs/PGNs. A user can choose a baseline after an
inconclusive match; that decision does not change the native test status.

NPS, search depth, validation loss, a larger network or a rating estimate does
not independently establish playing strength. Validate a new network's export,
parity and speed, then compare old/new networks with frozen search. Preserve
rejected ideas with conditions for a meaningful retest rather than silently
reusing their evidence.

Keep operational records in the current repository; summarize reusable lessons
without embedding volatile experiment status in global instructions. Reacquire
removed reference code at a pinned revision and review its license before use.
Preparing a kit does not authorize starting paid compute, changing a running
test, committing, pushing or publishing. Finish with identities, actual checks,
evidence limits and the next unmet gate.
