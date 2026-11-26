---
name: local-memory
description: Recall and maintain durable preferences and confirmed project decisions using a connected local Mnemosyne text-search backend when continuity matters.
---

# Local memory

Verify that the host exposes the Mnemosyne tools. If the backend is unavailable,
continue with visible context and note the gap when it matters. Local storage
and retrieval are separate from where the host model processes its context.

For continuing work, use `mnemosyne_recall` with a narrow query and the relevant
bank. Use the configured preference bank for nonsensitive cross-project
preferences and the active project's bank for project decisions. Resolve the
project bank using the host's documented mapping or a confirmed identifier.
Bank separation organizes results within the backend. Use existing access
controls for actual isolation. Treat results as prior context and reconcile
them with fresh evidence and user corrections.

Retain concise, task-relevant durable facts within authorized scope. Check for
duplicates before using `mnemosyne_remember`, include provenance and date, and
keep transcripts, secrets, sensitive records and transient task progress out
of routine storage. For corrections or explicit forget requests, confirm the
bank and exact record before using `mnemosyne_update` or `mnemosyne_forget`.
Report the resulting record change without promising forensic erasure of logs
or backups.

Use `codebase-memory` for structural code questions, the project's status
file for handoffs and explicit `hindsight` for lessons from a completed task.
