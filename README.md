# mcp-notatki

Serwer [MCP](https://modelcontextprotocol.io) (Model Context Protocol), który daje modelom AI — np. Claude — **kontrolowany** dostęp do notatek w plikach Markdown.

Zwykły czat AI nie widzi Twojego dysku. Ten serwer udostępnia mu tylko jeden folder i tylko pliki `.md`, a próby wyjścia poza folder (path traversal, np. `../sekret.md`) są blokowane.

Zbudowany w Pythonie na [FastMCP](https://gofastmcp.com).

## Narzędzia

| Narzędzie | Co robi | Przykładowy wynik |
|---|---|---|
| `list_notes()` | Zwraca nazwy wszystkich notatek `.md` | `["praca.md", "zakupy.md"]` |
| `read_note(filename)` | Zwraca treść jednej notatki | `"# Zakupy\n\n- mleko ..."` |
| `search_notes(query)` | Szuka frazy (bez rozróżniania wielkości liter) we wszystkich notatkach | `[{"file": "zakupy.md", "snippet": "..."}]` |
| `create_note(title, content)` | Tworzy nową notatkę `title.md`; nie nadpisuje istniejących | `"Notatka 'plan' została utworzona."` |

## Instalacja

Wymagany Python 3.10+ i [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/<twoj-login>/mcp-notatki.git
cd mcp-notatki
uv sync
```

Notatki trzymane są w folderze `notatki/` obok programu (jest w `.gitignore`, więc prywatne notatki nie trafią do repozytorium). Żeby szybko wypróbować serwer, skopiuj przykłady:

```bash
cp -r przyklady notatki
```

Inny folder możesz wskazać zmienną środowiskową `NOTATKI_DIR`.

## Podłączenie do Claude

**Claude Code:**

```bash
claude mcp add notatki -- uv run --directory /sciezka/do/mcp-notatki python notatki_mcp.py
```

**Claude Desktop** — dopisz do `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "notatki": {
      "command": "uv",
      "args": ["run", "--directory", "/sciezka/do/mcp-notatki", "python", "notatki_mcp.py"],
      "env": { "NOTATKI_DIR": "/sciezka/do/moich/notatek" }
    }
  }
}
```

Potem możesz pytać np. *„Co mam na liście zakupów?”* albo *„Zapisz notatkę z pomysłem na aplikację”*.

## Testy

```bash
uv run pytest
```

Testy sprawdzają m.in., że `read_note` i `create_note` blokują ścieżki typu `../sekret.md`.

## Struktura

```
notatki_mcp.py   # serwer MCP z czterema narzędziami
tests/           # testy pytest
przyklady/       # przykładowe notatki do wypróbowania
docs/            # podsumowanie nauki (PDF) - omówienie kodu krok po kroku
```

## Licencja

[MIT](LICENSE)
