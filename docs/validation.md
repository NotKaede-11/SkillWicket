# Validation

Run `python -B scripts/validate.py` from the repository, or invoke the script by
absolute path from another directory. It uses Python's standard library.

The validator checks this collection's single-line frontmatter subset,
folder/name identity, UI labels and prompt names, local Markdown links,
unfinished scaffold markers and selected private-path/credential patterns.
Ignored local files and Git metadata are outside its scope.

The validator reports the current skill and local link counts. Metadata,
links and public filenames are checked after edits. The validator has also
been exercised against disposable copies containing a broken reference,
private path, unfinished marker and
incorrect skill name; each defect was detected.

This is a collection-specific check, not a general YAML parser. More complex
metadata requires separate validation. Syntax and link checks do not establish
behavioral correctness or certify the absence of sensitive data.

An editorial review covers task boundaries, generic examples, replay semantics,
filesystem containment limits, bounded retries and evidence interpretation.
No live applications, model services or remote compute are exercised by the
repository validator. The inherited HITL shell template is optional and is not
executed by validation.

## Privacy review

Shareable files, including filenames, skill references, UI metadata,
licenses and helper scripts, were read during the privacy review. No personal
identity, private project reference, private contact information, private URL or
credential was found. Required upstream copyright credits remain in place.

Private backups were moved outside the repository and verified by file hashes.
They are excluded from both Git and ordinary archives of this folder. Future
additions still require a privacy review; automated pattern checks alone cannot
establish that content is suitable for sharing.
