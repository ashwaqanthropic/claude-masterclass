# MCP Connectors Cheatsheet

Model Context Protocol (MCP) lets Claude connect to external tools and data sources.

---

## How MCP Works

```
Claude ←→ MCP Server ←→ External Tool / Data Source
```

- Claude calls tools exposed by an MCP server
- MCP servers can wrap APIs, databases, files, CLIs, etc.
- Configure servers in `.claude/settings.json` or globally in `~/.claude/settings.json`

---

## Adding an MCP Server (settings.json)

```json
{
  "mcpServers": {
    "my-server": {
      "command": "npx",
      "args": ["-y", "@my-org/mcp-server-name"],
      "env": {
        "API_KEY": "your-key-here"
      }
    }
  }
}
```

---

## Popular MCP Servers

| Server | Install | What it does |
|--------|---------|-------------|
| **GitHub** | `@modelcontextprotocol/server-github` | Read/write repos, PRs, issues |
| **Filesystem** | `@modelcontextprotocol/server-filesystem` | Read/write local files |
| **PostgreSQL** | `@modelcontextprotocol/server-postgres` | Query a Postgres database |
| **Brave Search** | `@modelcontextprotocol/server-brave-search` | Web search |
| **Slack** | `@modelcontextprotocol/server-slack` | Read/send Slack messages |
| **Google Drive** | `@modelcontextprotocol/server-gdrive` | Access Google Drive files |
| **Puppeteer** | `@modelcontextprotocol/server-puppeteer` | Browser automation |

---

## Minimal MCP Server (Python)

```python
from mcp.server import Server
from mcp.server.stdio import stdio_server
import mcp.types as types

server = Server("my-tool")

@server.list_tools()
async def list_tools():
    return [
        types.Tool(
            name="get_data",
            description="Fetch data for a given ID",
            inputSchema={
                "type": "object",
                "properties": {"id": {"type": "string"}},
                "required": ["id"]
            }
        )
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict):
    if name == "get_data":
        return [types.TextContent(type="text", text=f"Data for {arguments['id']}")]

async def main():
    async with stdio_server() as streams:
        await server.run(*streams, server.create_initialization_options())

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
```

---

## Minimal MCP Server (Node.js)

```javascript
import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";

const server = new Server({ name: "my-tool", version: "1.0.0" });

server.setRequestHandler("tools/list", async () => ({
  tools: [{
    name: "get_data",
    description: "Fetch data for a given ID",
    inputSchema: {
      type: "object",
      properties: { id: { type: "string" } },
      required: ["id"]
    }
  }]
}));

server.setRequestHandler("tools/call", async (req) => ({
  content: [{ type: "text", text: `Data for ${req.params.arguments.id}` }]
}));

const transport = new StdioServerTransport();
await server.connect(transport);
```

---

## Debugging MCP

```bash
# Test a server manually
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}' | node my-server.js

# Check Claude Code sees your server
claude --mcp-debug
```

---

## Common Patterns

| Goal | Pattern |
|------|---------|
| Wrap a REST API | MCP server calls `fetch()` / `requests` and returns results |
| Query a database | MCP server runs SQL and returns rows as JSON |
| Read local files | Use the built-in filesystem server — no custom code needed |
| Run a CLI tool | MCP server uses `subprocess` / `child_process` |
