# Contributing to Skillspindle

Keep each skill focused on a recurring task and the decisions that improve its
outcome. Describe when it applies, what evidence it needs and what completion
looks like. Use generic or synthetic examples.

## Add or update a skill

1. Use `skills/<lowercase-hyphenated-name>/SKILL.md` with `name` and `description`
   frontmatter. Keep the description specific enough for an agent to select it.
2. Put conditional details in linked references. Include scripts or assets only
   when the workflow needs them, and verify changed scripts before submission.
3. Keep UI metadata in `agents/openai.yaml` consistent with the skill. Preserve
   existing invocation settings unless the change explicitly concerns them.
4. Update the README catalog and any affected links.
5. Run `python -B scripts/validate.py`, then review all changed content and
   filenames for personal details, private project references and credentials.

The validator supports this collection's simple metadata subset. More complex
frontmatter requires separate validation. Passing it does not establish that a
skill behaves correctly or that its content is safe to publish.

## Privacy and attribution

Keep private provenance, real user data and rollback copies outside the
repository. Public examples must not reveal project identities, personal paths,
private URLs or contact details. Retain third-party license and copyright
notices, and describe adaptations in `THIRD_PARTY_NOTICES.md`.

New contributions use the repository's MIT license. Describe the concrete
behavior changed and the verification performed. Keep commits and publishing
within the scope authorized by the repository owner.
