import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";

const files = [
  "claude-code/.mcp.json",
  "claude-desktop/claude_desktop_config.json",
  "cursor/.cursor/mcp.json",
  "windsurf/mcp_config.json",
  "cline/cline_mcp_settings.json",
  "gemini-cli/settings.json",
];

test("all MCP client configs are valid JSON referencing peoplesearch", () => {
  for (const f of files) {
    const obj = JSON.parse(fs.readFileSync(f, "utf8"));
    assert.ok(obj.mcpServers && obj.mcpServers.peoplesearch, `Missing peoplesearch in ${f}`);
  }
});
