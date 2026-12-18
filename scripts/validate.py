# /// script
# requires-python = ">=3.14,<3.15"
# dependencies = []
# ///
"""Validate the plugin package and its MCP metadata."""

import json
import re
from pathlib import Path


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    validate_plugin(root)
    for markdown in [root / "README.md", *(root / "docs").glob("*.md")]:
        check_links(markdown, root)
    print("Validated plugin manifests/catalogs, links, and MCP metadata.")


def validate_plugin(root: Path) -> None:
    portable = json.loads((root / "plugin.json").read_text())
    claude = json.loads((root / ".claude-plugin/plugin.json").read_text())
    for field in ("name", "version", "description", "author", "homepage", "repository", "license"):
        if portable[field] != claude[field]:
            raise ValueError(f"Plugin manifests disagree on {field}")
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", portable["version"]):
        raise ValueError("Plugin version must be a release version")
    if claude["mcpServers"] != "./.mcp.json":
        raise ValueError("Claude manifest must reference its bundled MCP configuration")
    for filename, transport in (("mcp.json", "streamable-http"), (".mcp.json", "http")):
        servers = json.loads((root / filename).read_text())["mcpServers"]
        if servers != {"scuba": {"type": transport, "url": "https://api.scuba.app/mcp/"}}:
            raise ValueError(f"Unexpected endpoint, transport, or credential fields in {filename}")
    for filename in ("openai/plugin.json", "claude/.claude-plugin/plugin.json",
                     "cursor/.cursor-plugin/plugin.json", ".cursor-plugin/plugin.json"):
        manifest = json.loads((root / filename).read_text())
        for field in ("name", "version", "repository"):
            if manifest[field] != portable[field]:
                raise ValueError(f"Platform manifest disagrees on {field}: {filename}")
    for filename in ("openai/mcp.json", "claude/.mcp.json", "cursor/mcp.json"):
        servers = json.loads((root / filename).read_text())["mcpServers"]
        if set(servers) != {"scuba"} or servers["scuba"]["url"] != "https://api.scuba.app/mcp/":
            raise ValueError(f"Unexpected platform MCP endpoint: {filename}")
    for filename in (".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json"):
        catalog = json.loads((root / filename).read_text())
        if catalog["name"] != "scuba" or len(catalog["plugins"]) != 1:
            raise ValueError(f"Unexpected catalog identity or plugin count: {filename}")
        entry = catalog["plugins"][0]
        if entry["name"] != portable["name"]:
            raise ValueError(f"Catalog and plugin names differ: {filename}")
        source = entry["source"]
        if isinstance(source, dict):
            if source["source"] != "local":
                raise ValueError("Distribution catalog must install its bundled plugin")
            source = source["path"]
            if entry["policy"] != {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}:
                raise ValueError("Unexpected catalog installation/authentication policy")
        if source != "./":
            raise ValueError(f"Catalog must resolve the repository-root plugin: {filename}")


def check_links(markdown: Path, boundary: Path) -> None:
    for target in re.findall(r"\]\(([^)]+)\)", markdown.read_text()):
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target) or target.startswith("#"):
            continue
        path = (markdown.parent / target.split("#", 1)[0]).resolve()
        if not path.is_relative_to(boundary.resolve()) or not path.exists():
            raise ValueError(f"Missing or unbundled reference in {markdown}: {target}")


if __name__ == "__main__":
    main()
