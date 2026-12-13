---
name: electron-vault-safety
description: Implement or review Electron applications that read and mutate a local file vault. Use for IPC filesystem boundaries, move/rename failures, recoverable deletion and settings persistence.
---

# Electron vault safety

Keep filesystem authority in the main process behind narrow IPC operations.
Validate the sender, payload and active vault for each request. The renderer
supplies a logical relative path, not a trusted absolute destination.

## Contain both ends of a mutation

Resolve source and destination against the canonical active vault root. Validate
containment by path components: compute a relative path and reject a parent
component, a remaining absolute path or a different volume. Treat the root
itself separately and reject destructive operations against it.

A raw `target.startsWith(root)` test accepts siblings such as `vault-backup`.
Lexical checks also do not establish physical containment through symlinks or
Windows junctions. Resolve existing sources and destination ancestors physically;
reject or explicitly handle reparse-point traversal. Creating a new destination
requires validating its existing parent before creation. Do not claim this
eliminates races from hostile concurrent filesystem changes; stronger isolation
may be necessary for that threat model.

Use temporary synthetic vaults until mutations and recovery are verified. Bind
operations to a vault identity so switching vaults cannot redirect a stale IPC
request into another folder. Preserve context isolation and avoid exposing raw
Node or unrestricted filesystem methods to the renderer.

## Preserve data and visible state

- Move deleted content to a recoverable trash location with original path and
  deletion identity. Handle destination collisions explicitly on delete/restore.
- Write through a temporary file and replace atomically where supported. Handle
  cross-volume moves separately; a rename is not universally atomic or available.
- Commit UI changes only on successful IPC acknowledgment, or roll back a failed
  optimistic change. Reconcile file watchers to prevent duplicate move events.
- Load saved settings before allowing defaults to overwrite them. Flush pending
  debounced writes on controlled shutdown and handle write failures visibly.

Verify traversal, sibling-prefix paths, mixed separators, drive changes,
junction/symlink escape, missing parents, name collisions, permission failure,
delete/restore, Unicode filenames, rapid edits and restart persistence. Use
disposable files and verify their contents, not only the UI tree. Report the
tested platform and any containment cases that could not be exercised.
