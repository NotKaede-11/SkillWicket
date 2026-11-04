# Measurement and recovery checks

## Match kit identity

Check that manifest, bootstrap and actual remote input layout agree. An archive
hash cannot verify a directory produced by dataset extraction. Either preserve
the archives and their hashes, or declare and hash the expanded files. Record
integrity failures as setup failures, without converting them to SPRT outcomes.

Record the pilot separately from production. A useful pilot verifies inputs,
engine launch, settings, opening/pairing behavior, outputs and recovery archive
creation. A kit assembled locally is still awaiting Linux/remote verification
until that verification actually runs.

## Results and decisions

Record the result's source and completeness, candidate/control identities,
normal/abnormal outcomes, W/L/D, game count, LLR, configured boundaries, native
status, stop reason and user decision independently. Reconcile the counts.
Only the declared test's verified terminal boundary supports its PASS/FAIL label.

Preserve an early acceptance or rejection as a user decision even when its match
is statistically inconclusive. A later experiment starts with its own frozen
control; do not pool old evidence after changing binaries, network, openings,
time control or statistical design. Keep historical settings intact.

## Network and reference work

Separate datagen implementation, validated records, successful training,
compatible export, parity, speed and held-out playing-strength results. A larger
network, dataset mixture or epoch count establishes none of the later gates on
its own. Compare networks with frozen search before attributing a gain to weights.

Keep recovery files outside ephemeral compute storage and verify their identities
before resuming. Record removed reference repositories as historical influences;
reacquire a pinned revision and its license for new source comparisons. Public
summaries retain exact version/list/time-control attribution without promoting
local estimates into official ratings.
