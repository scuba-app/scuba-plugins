# Maintaining Scuba plugins

## Package and maintain

This repository is the canonical source for Scuba's platform plugin packages and MCP metadata. Scuba's skills live in Scuba and are served over MCP, not shipped here.

- `plugin.json` and `mcp.json`: portable plugin package.
- `.agents/plugins/marketplace.json`: Codex catalog.
- `.claude-plugin/plugin.json` and `.mcp.json`: Claude-compatible package metadata and MCP configuration.
- `.claude-plugin/marketplace.json`: Claude catalog.
- `.cursor-plugin/plugin.json`: Cursor metadata for the root plugin.

The catalogs distribute the same endpoint. They are GitHub-hosted
catalogs, not listings in the vendors' official directories. Official directory
submission is separate. This follows [OpenAI's plugin packaging guide](https://developers.openai.com/plugins/build/plugins)
and [Claude's marketplace guide](https://code.claude.com/docs/en/plugin-marketplaces).

Validate the package and links:

```bash
uv run scripts/validate.py
claude plugin validate . --strict
claude plugin validate .claude-plugin/plugin.json --strict
```

Python is used only for validation, not by the installed workflows. Bump the version
in all plugin manifests when shipping plugin changes; installed clients can cache
by version. Git release tags are not required.

## Platform packages and compatibility

`openai/`, `claude/`, and `cursor/` are complete platform packages. Build complete,
self-contained ZIPs with `python3 scripts/package.py --output /tmp/scuba-packages`.
The Claude package remains at `claude/`, so marketplace applications pointing to
that directory keep the same source path. Replace previously uploaded ZIPs so
they no longer include the old skills.
For local Claude development, use `claude --plugin-dir .` from this repository.
Cursor packages can be submitted to its marketplace; vendor directory publication
is separate from this GitHub repository. The remote MCP registry record stays in
`registry/server.json` and the hosted endpoint remains `https://api.scuba.app/mcp/`.

All new installs use `scuba-app/scuba-plugins`. The former `scuba-skills`
repository is archived; its original commit history remains available. See [installation checks](installation-checks.md).

