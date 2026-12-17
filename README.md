# Scuba plugins and skills

Connect your agent to your saved context in [Scuba](https://scuba.app). Search
Captures and Collections, save useful findings, and give your agents your team's
long-term memory: Scuba remembers the specs, decisions, and lessons, so each new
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
Scuba connection or follow the [MCP setup guide](skills/scuba-setup/references/mcp-setup.md).

### MCP only

Connect your client's remote HTTP MCP integration to `https://api.scuba.app/mcp/`
and sign in. See the [MCP setup guide](skills/scuba-setup/references/mcp-setup.md)
for client configuration.

## Use it

For general Scuba context, ask:

> Find the Captures about our onboarding decisions and summarize them.

Memory works without setup: your agent searches everything you can see in Scuba.
To tell your project's agents where to save, run:

> Use scuba-setup to say where this project's memory goes.

Then ask:

> Before we change the sync architecture, recall the spec and past decisions from Scuba.

> Let's write the spec for this in Scuba before we build it.

> Review this PR against what Scuba remembers about this area.

> Save why we chose this approach to Scuba, with the PR link.

| Skill | What it does |
| --- | --- |
| `scuba-setup` | Connect Scuba and say where a project's memory goes. |
| `scuba-memory` | Recall specs and decisions before work, write the spec before building, keep it true after, and bring memory into reviews. |

## More

- [Team setup](docs/team-setup.md)
- [Maintaining and building packages](docs/maintaining.md)
- [Support](https://scuba.app/support) · [Privacy](https://scuba.app/privacy) · [Terms](https://scuba.app/terms)

[MIT license](LICENSE).
