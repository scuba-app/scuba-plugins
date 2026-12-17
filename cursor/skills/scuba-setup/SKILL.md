---
name: scuba-setup
description: Connect an agent to Scuba MCP and tell a project where its memory goes. Use when setting up Scuba, when Scuba tools are missing or signed out, or when a team wants to name the collection its agents save to.
license: MIT
---

# Set up Scuba

Get the person's agent connected to Scuba, then optionally tell their project where
its memory is saved. Recall works without any project setup. Keep credentials in the
MCP client's own sign-in store, never in project files.

## Connect

1. Reuse a working Scuba connection. Match tools by capability, not prefix (older
   connections may be named Flashback).
2. If tools are missing or signed out, follow [MCP setup](references/mcp-setup.md).
   Prefer enabling an installed Scuba plugin over adding a standalone server. Merge
   configuration without replacing other servers. Let the person complete sign-in
   in their browser; never ask for or store their token.
3. Use `get_me` to confirm the account. Check reads (`search`, `read_capture`) and,
   separately, writes (`create_text_capture`, `add_captures_to_collection`).

## Say where memory goes (optional)

1. Check the project's instructions first. If they already name a memory
   collection, verify and reuse it; don't add a second line or replace it unless the
   person asks.
2. Otherwise find the collection the team wants agents to save to (a URL, id, or a
   search of `types: ["collection"]`). If several match, let the person choose. Verify
   it with `get_collection_by_id`.
3. Create a collection only when asked, with the name they agree to. It starts
   private: guide them through sharing in Scuba, and report sharing as unverified
   unless a teammate checked.
4. Offer to add the [agent guidance snippet](assets/agent-guidance.md) to the
   project's `AGENTS.md` or `CLAUDE.md` (or the person's project instructions), with
   the collection's link filled in. Preserve other guidance and follow symlinks. For
   a public repository where the person doesn't want the link published, use the
   collection's exact name and tell them agents will ask if it matches more than one.

## Verify and report

- Run a small `search`. An empty result is valid; a sign-in error is not.
- Verification is read-only by default. Run a write test only when asked: one
  labeled temporary note, audience approval before adding it to a shared collection,
  read it back, then undo membership and creation in that order.
- Report the account, the collection link, and which of read, write, sharing, and
  cleanup were actually verified.
