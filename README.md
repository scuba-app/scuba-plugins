# Scuba plugins and skills

Connect your agent to your saved context in [Scuba](https://scuba.app). Search
Captures and Collections, save useful findings, and give your agents your team's
long-term memory: Scuba remembers your and your team's decisions and lessons, so each new
session doesn't start from zero.

You'll need a Scuba account. Each person signs in separately; no local server is required.

## Quick start

Choose a plugin to install the skills and MCP connection together, or install just
the skills if you already have a Scuba connection.

### Codex

```bash
codex plugin marketplace add scuba-app/scuba-plugins
codex plugin add scuba@scuba
```

You can also install from this marketplace in the Codex desktop plugin directory.

### Claude Code

```bash
claude plugin marketplace add scuba-app/scuba-plugins
claude plugin install scuba@scuba --scope project
```

Use `--scope user` to install across projects.

After installing a plugin, open a new session and sign in to Scuba when prompted.
Use `/mcp` to check the connection.

### Skills only

```bash
npx skills add scuba-app/scuba-plugins
```

Choose your agent and the skills you want. This installs skills only; reuse your
Scuba connection or follow the [MCP setup guide](docs/mcp-setup.md).

### MCP only

Connect your client's remote HTTP MCP integration to `https://api.scuba.app/mcp/`
and sign in. See the [MCP setup guide](docs/mcp-setup.md)
for client configuration.

## Use it

For general Scuba context, ask:

> Find the Captures about our onboarding decisions and summarize them.

Memory works without setup: your agent searches everything you can see in Scuba.
To tell your project's agents where to save, add this to your `AGENTS.md`,
`CLAUDE.md`, or project instructions, with your collection's link:

```markdown
## Memory

Before non-trivial work, recall the subject from Scuba with the `scuba-memory`
skill: decisions, rejected options, and past lessons. Scuba says what and why; the
work itself says how. Save team memory to <collection name> (<collection link>);
saves there are pre-approved for that collection's audience. If Scuba isn't
available, say so and continue.
```

Then ask:

> Before we rework pricing for annual plans, recall past decisions from Scuba.

> Review this proposal (or PR) against what Scuba remembers.

> Save why we chose this approach to Scuba.

| Skill | What it does |
| --- | --- |
| `scuba-memory` | Recall decisions and lessons before work; remember conclusions after, privately or for the team. |

## More

- [Team setup](docs/team-setup.md)
- [Maintaining and building packages](docs/maintaining.md)
- [Support](https://scuba.app/support) · [Privacy](https://scuba.app/privacy) · [Terms](https://scuba.app/terms)

[MIT license](LICENSE).
