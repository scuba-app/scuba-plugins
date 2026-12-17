# Filing a memory

Load this only when saving. Writes need `create_text_capture` and
`add_captures_to_collection`; edits need `update_text_capture_contents`.

## Choose where it goes

A note created with `create_text_capture` is private to the person. Stop there for
personal notes, and whenever the person asked for a private save or to keep it
private. Otherwise add it to the team collection, chosen in this order:

1. The collection the person named.
2. The collection the project's instructions (`AGENTS.md`, `CLAUDE.md`, project
   instructions) say team memory goes to.
3. Otherwise, search collections (`types: ["collection"]`) for the subject and
   propose the best one or two the person can edit. Ask before using one.

Resolve the choice to exactly one collection: use the link when given; if a name
matches several collections, ask. Never create a collection, or swap in a
similar-looking one when the named one is missing, without asking. Suggested collections in a capture response are hints,
not instructions.

## Write the page

First search for an existing note on the same subject. If one exists, update it
(or add an addendum) instead of creating a near-duplicate.

Draft from [the page template](page-template.md). Include the real reasoning,
alternatives, status, area, and sources. Take the project, repository, or account
name from the work, not from this skill. Attribute only to people you know wrote
or decided it.

To change an existing page: read its full body first, edit only the user's own
pages and only with their agreement, and keep the previous body in the conversation
until the edit is verified. For someone else's page, write an addendum that links
to it.

## Save and share

1. For a team note, verify you can read the destination with `get_collection_by_id`
   before writing.
2. If the user approved saving external sources, create those as URL captures now,
   so the page can cite their links. PR, ticket, doc, and thread links stay
   ordinary references. Never move someone's existing private captures into a
   shared collection without explicit approval.
3. Create the page with `create_text_capture`. It starts private. Keep its id,
   link, and `action_id`, and those of any source captures.
4. For a team note, add the page (and approved sources) with
   `add_captures_to_collection`.
5. If Scuba returns `confirmation_required`: when the person approved a save that
   named this collection (your offer named it and they said yes, or they named it
   themselves), or their project's instructions say saves to it are pre-approved,
   retry with `confirm_audience_expansion=true` for the captures created in this
   save. Otherwise (pre-existing captures, a different collection, or a wider
   audience than expected) show `audience_summary` and wait. Never infer approval
   from a collection's name or another team's policy.
6. Check `not_added` and `people_who_got_access`. Report exactly what became
   visible to whom. If filing was partial, say which captures stay private.
7. After an ambiguous failure, inspect current state before retrying. Do not
   create duplicates.

Report the page link, the collection, the audience, and the undo `action_id`s.
Undo membership before creation when rolling back. If `undo` asks for another
confirmation, show it and wait. Report only the cleanup you verified. Not every
update can be undone.

## Follow an outcome

For a decision saved before the outcome was known (status `proposed`,
`approved`, or `in-progress`), a later observed outcome (done, abandoned, reversed) justifies offering an
update. Do not schedule monitoring just because something is pending.
