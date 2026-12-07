# mcp-notatki

[![tests](https://github.com/Azarion24/mcp-notatki/actions/workflows/tests.yml/badge.svg)](https://github.com/Azarion24/mcp-notatki/actions/workflows/tests.yml)
![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)
![FastMCP](https://img.shields.io/badge/FastMCP-4.x-purple)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

An [MCP](https://modelcontextprotocol.io) (Model Context Protocol) server that gives AI models such as Claude **controlled** access to Markdown notes.

A regular AI chat can't see your disk. This server exposes a single folder and only `.md` files, and blocks attempts to escape that folder (path traversal, e.g. `../secret.md`).

Built in Python with [FastMCP](https://gofastmcp.com). Tool descriptions and messages are in Polish (*notatki* means *notes*).

## Tools

| Tool | What it does | Example result |
|---|---|---|
| `list_notes()` | Lists all `.md` notes | `["praca.md", "zakupy.md"]` |
| `read_note(filename)` | Returns the content of a note | `"# Lista zakupów\n\n- mleko ..."` |
| `search_notes(query)` | Case-insensitive search across all notes, returns files with a snippet | `[{"file": "zakupy.md", "snippet": "..."}]` |
| `create_note(title, content)` | Creates `title.md`; never overwrites an existing note | `"Notatka 'plan' została utworzona."` |

## Security

Every file name coming from the model goes through `_safe_path()`, which resolves the path and accepts it only if it points directly inside the notes folder. This rejects `../`, absolute paths and subfolders, both when reading and creating notes, and the check runs before any file access, so it does not reveal whether files outside the folder exist. The tests in `tests/` cover these cases.

## Installation

Requires Python 3.10+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Azarion24/mcp-notatki.git
cd mcp-notatki
uv sync
```

Notes are stored in the `notatki/` folder next to the server. It is git-ignored, so private notes never end up in the repository. To try the server quickly, copy the sample notes:

```bash
cp -r examples notatki
```

You can point the server at another folder with the `NOTATKI_DIR` environment variable.

## Connecting to Claude

**Claude Code:**

```bash
claude mcp add notatki -- uv run --directory /path/to/mcp-notatki python notatki_mcp.py
```

**Claude Desktop**: add this to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "notatki": {
      "command": "uv",
      "args": ["run", "--directory", "/path/to/mcp-notatki", "python", "notatki_mcp.py"],
      "env": { "NOTATKI_DIR": "/path/to/my/notes" }
    }
  }
}
```

Then just ask, e.g. *"What's on my shopping list?"* or *"Save a note with my app idea"*.

## Tests

```bash
uv run pytest
```

CI runs the tests on Linux and Windows with Python 3.10 and 3.14.

## Project structure

```
notatki_mcp.py   # MCP server with four tools
tests/           # pytest tests, including path traversal cases
examples/        # sample notes (in Polish) to try the server
```

## License

[MIT](LICENSE)
