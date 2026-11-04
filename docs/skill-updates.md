# Skill structure

Each skill owns a distinct workflow. Supporting references cover conditional
details without making every task load the entire collection.

| Skill | Supporting guidance |
| --- | --- |
| Agent architecture audit | Local inference, queue lifecycle, checkpoint and serialization boundaries |
| Diagnosing bugs | Reproduction probes for rendering, replay, IPC and remote input failures |
| Development log | Measurement identity, recovery evidence and result interpretation |
| Offline sync integrity | Replay invariants and calendar boundary examples |
| Local AI pipelines | Configurable curriculum constraints and export validation |

The compact interface skill focuses on operational density. The experiment
skill defines reproducible comparisons, while the development log maintains the
records around implementation and decisions. They can be used independently.

Skills preserve the requested scope and the host's authorization boundaries.
Preparing an artifact does not authorize publishing it or starting external work.
