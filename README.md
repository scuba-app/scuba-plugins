# Scuba plugins

Connect your agent to [Scuba](https://scuba.app): search your Captures and
Collections, save useful findings, and give your agents your team's long-term
memory.

You'll need a Scuba account. Each person signs in separately; no local server is required.

## Quick start

The plugin adds the Scuba MCP connection. It ships no skills: Scuba serves its
skills over MCP, so they stay current without a plugin update.

### Codex

```bash
codex plugin marketplace add scuba-app/scuba-plugins
codex plugin add scuba@scuba
```

You can also install from this marketplace in the Codex desktop plugin directory.

### Claude Code

```bash
claude plugin marketplace add scuba-app/scuba-plugins
claude plugin install scuba@scuba --scope user
```

Use `--scope project` to install for one repository.

After installing, open a new session and sign in to Scuba when prompted. Use
`/mcp` to check the connection.

### Other clients

Connect your client's remote HTTP MCP integration to `https://api.scuba.app/mcp/`
and sign in. See the [MCP setup guide](docs/mcp-setup.md).

## Set up memory

Ask your agent:

> Find the Scuba setup skill and run it.

Setup connects your agent's memory to Scuba and, if your team has one, names the
collection where team memory goes. Then try:

> Before we rework pricing for annual plans, recall what we decided before.

## More

- [Team setup](docs/team-setup.md)
- [Maintaining and building packages](docs/maintaining.md)
- [Support](https://scuba.app/support) · [Privacy](https://scuba.app/privacy) · [Terms](https://scuba.app/terms)

[MIT license](LICENSE).
