# Public content boundary

Describe skills through generic capabilities and synthetic examples. Keep
private project names, work history, source-document inventories, personal
identities, private URLs and workstation paths out of shareable content,
including filenames, metadata, examples and README tables.

Store private provenance and rollback copies outside this repository so folder
archives cannot include them. Reserve ignored `.local/` for non-sensitive
temporary checks. Check both file contents and Git-visible paths after edits.
Never force-add private records. Retain required third-party attribution and
license notices.

Run `python -B scripts/validate.py` after editing skills or documentation. Review
privacy separately: the validator's pattern checks are not an exhaustive audit.
Publishing and pushing require an explicit instruction from the user.
