---
name: scuba-setup
description: Connect Scuba MCP and choose which Scuba collections a project reads first and saves to. Use when setting up Scuba skills, adding or changing a project's memory collections, or troubleshooting missing Scuba access.
license: MIT
---

# Set up Scuba memory

Connect the user's agent to Scuba and, optionally, record which collections their
project's memory lives in. Recall works without any configuration; configuration
only tells agents where to look first and where to save. Keep credentials in the
MCP client's authentication store, never in project files.

## Connect

1. Identify the target project and current agent. Reuse a working Scuba connection;
   match tools by capability, not by prefix (older connections may be named
   Flashback).
2. If tools are missing or unauthenticated, follow [MCP setup](references/mcp-setup.md).
   Prefer enabling an installed Scuba plugin over adding a standalone server. Merge
   configuration without replacing other servers. Let the user complete OAuth in
   their browser; never request or store their token.
3. Use `get_me` to confirm the account. Check reads (`search`, `get_collection_by_id`,
   `get_captures_by_id`, `read_capture`) and, separately, writes
   (`create_text_capture`, `add_captures_to_collection`).

## Choose collections

Organize by subject, the way the team browses. A project usually needs one to a
few collections, for example engineering decisions, product specs and journeys,
and security and privacy. Search will find memory anywhere, so the goal is a
sensible home for each kind of note, not one bucket for everything.

1. Read `<project root>/.scuba/config.json` if it exists. Keep existing entries
   unless the user wants them changed. Version 1 files can stay as they are or be
   rewritten to version 2 when the user adds a collection.
2. For each kind of note the user wants to keep, find the existing collection
   (accept a URL or id, or search `types: ["collection"]`). If several match, let
   the user choose. Verify each id with `get_collection_by_id`.
3. Create a collection only when the user asks, with the name they agree to. It
   starts private: guide them through sharing in Scuba, and do not claim a name
   like "Eng Wiki" makes it shared. A successful read by one account does not prove
   teammates have access; report sharing as unverified unless someone checked.
4. Write a one-line `holds` for each collection, in the team's words, and mark at
   most one `default`.

## Save the configuration

Write `<project root>/.scuba/config.json` (the same root you read from, not the
current folder) following [the example](assets/scuba-config.example.json)
and [the schema](assets/scuba-config.schema.json). The `scuba-memory` skill's
configuration reference explains each field. The file selects destinations; it does not authorize publishing.

A private team repository can commit it. For a public repository, add the file to
`.gitignore`. When visibility is unknown, leave it untracked until the user
decides. Never put team settings in the skill package.

Offer the [agent guidance snippet](assets/agent-guidance.md) for the project's
`AGENTS.md` or `CLAUDE.md`, preserving other guidance and following symlinks.

## Verify and report

- Re-read the saved JSON and fetch each configured collection.
- Run a small `search`. An empty result is valid; an auth error is not.
- Verification is read-only by default. Run a write smoke test only when asked:
  one labeled temporary note, audience approval before adding it to a shared
  collection, read it back, then undo membership and creation in that order.
- Report the config path, collection links, the account, and which of read, write,
  sharing, and cleanup were actually verified.
