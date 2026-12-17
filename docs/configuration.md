# Configuration contract

`.scuba/config.json` is a Scuba skills convention, not an MCP, Codex, Claude
Code, or Agent Skills standard. It is optional: without it, agents still recall
from everything the signed-in person can see in Scuba.

## What it does

It lists the collections a project's memory usually lives in and what each holds.
Agents use it to pick where a new note goes and to add one targeted search next to
the library-wide one. It never limits recall to those collections, never grants
access, and never authorizes a write or an audience expansion.

Read it from the root of the repository being worked on. If the session started
elsewhere (for example a parent folder of several checkouts), the agent looks in
the repository the task is about.

## Fields (version 2)

| Field | Required | Meaning |
| --- | --- | --- |
| `version` | Yes | Integer `2`. |
| `collections[].id` | Yes | UUID of a Scuba collection. |
| `collections[].holds` | Yes | One line, in the team's words, on what belongs there. |
| `collections[].default` | No | Fallback for notes no other `holds` fits. At most one. |

Version 1 (`engineering_memory.collection_id`) is still valid and is read as one
default collection holding engineering memory. Unknown versions or fields are
reported rather than guessed around. See the
[example](../skills/scuba-setup/assets/scuba-config.example.json) and
[JSON Schema](../skills/scuba-setup/assets/scuba-config.schema.json).

## Organizing collections

Organize by subject, the way people browse: for example engineering decisions,
product specs and journeys, security and privacy, customer research. Search
handles many collections; the config only gives each kind of note an obvious home.
A team can list the same collections from several repositories.

## Sharing the configuration

A private repository can commit the file. For a public repository, ignore it and
share a template without real ids. With unknown visibility, keep it untracked
until the user decides. Collections created through MCP start private; sharing is
a separate step in Scuba, and one account's successful read does not prove team
access.

## Failure behavior

A missing, malformed, or inaccessible entry never redirects a write to another
collection. For recall, the agent skips the targeted search and still searches the
library. An explicit save request resolves the destination with the user.

## Plugin and MCP configuration

The plugin bundles the Scuba endpoint; each person signs in through their client.
For standalone skills, see [manual MCP setup](../skills/scuba-setup/references/mcp-setup.md#manual-connection-alternative).
The Codex `agents/openai.yaml` files declare the MCP dependency; they are not
destination settings.
