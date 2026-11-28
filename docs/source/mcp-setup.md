# MCP Server Setup

TuViMCP exposes four read-only, stateless tools over the [Model Context Protocol](https://modelcontextprotocol.io/):

- [`generate_horoscope`](tools/generate_horoscope.md)
- [`get_van_han`](tools/get_van_han.md)
- [`convert_calendar`](tools/convert_calendar.md)
- [`get_auspicious_info`](tools/get_auspicious_info.md)

## Running the Server

### Stdio Transport (Default)

Used by local desktop clients such as **Claude Desktop** and **Cursor**:

```bash
tuvi-mcp
# or equivalently:
python -m tuvi_mcp
```

### Streamable HTTP Transport

Used for remote deployments, containers, or shared local services (defaults to `127.0.0.1:1850`):

```bash
tuvi-mcp --http
tuvi-mcp --http --host 0.0.0.0 --port 9000
```

## Client Configuration

### Claude Desktop

Add an entry to your `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "tuvi-horoscope": {
      "command": "/path/to/.venv/bin/tuvi-mcp",
      "args": []
    }
  }
}
```

### Cursor

Open **Settings → Features → MCP → + Add New MCP Server**:

| Field | Value |
|---|---|
| **Name** | `TuViMCP` |
| **Type** | `command` |
| **Command** | `/path/to/.venv/bin/tuvi-mcp` |

### Generic HTTP MCP Clients

Start the server with `tuvi-mcp --http --port 1850` and point your MCP client at:

```text
http://127.0.0.1:1850/mcp
```

## Recommended Agent Workflow

When building prompts or agents on top of TuViMCP:

1. **Birth chart lookup:** Call `generate_horoscope` directly with either Solar (`is_solar=true`) or Lunar (`is_solar=false`) birth details — no prior `convert_calendar` call is needed.
2. **Transit (*Vận Hạn*) for a Solar date:** First call `convert_calendar(day, month, year, from_solar=true)` to obtain the Lunar date, then pass that Lunar year/month/day into `get_van_han`.
3. **Auspicious day check:** Call `get_auspicious_info` directly with either Solar or Lunar dates (omitted date fields default to today).
4. **Non-Vietnam births:** Pass `timezone` (e.g. `-5` for EST, `"5:30"` for IST, `9` for JST) alongside the birthplace local clock time in `hour_val`.
