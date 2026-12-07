import os
from pathlib import Path
from fastmcp import FastMCP

#Inicjalizacja serwera
mcp = FastMCP("Notatki Markdown")

#Katalog notatek - domyślnie folder "notatki" obok programu,
#można go zmienić zmienną środowiskową NOTATKI_DIR
NOTES_DIR = Path(
    os.environ.get("NOTATKI_DIR", Path(__file__).parent / "notatki")
).resolve()


def _safe_path(filename: str) -> Path | None:
    """Zwróć ścieżkę w NOTES_DIR albo None, gdy nazwa próbuje z niego wyjść."""
    path = (NOTES_DIR / filename).resolve()
    #Walidacja ścieżki - chroni przed path traversal
    if path.parent != NOTES_DIR:
        return None
    return path

@mcp.tool
def list_notes() -> list[str]:
    """Wymień wszystkie notatki Markdown w katalogu."""
    if not NOTES_DIR.exists():
        return []
    return sorted([
        f.name for f in NOTES_DIR.glob("*.md")
    ])

@mcp.tool
def read_note(filename: str) -> str:
    """Przeczytaj zawartość konkretnej notatki."""
    path = _safe_path(filename)
    if path is None:
        return "Niedozwolona ścieżka"
    if not path.exists() or not path.suffix == ".md":
        return f"Nie znaleziono notatki: {filename}"
    return path.read_text(encoding="utf-8")

@mcp.tool
def search_notes(query: str) -> list[dict]:
    """Wyszukaj frazę w notatkach. Zwraca pliki + fragmenty."""
    results = []
    for note in sorted(NOTES_DIR.glob("*.md")):
        text = note.read_text(encoding="utf-8")
        if query.lower() in text.lower():
            #Znajdź pierwsze wystąpienie i wyciągnij kontekst
            idx = text.lower().find(query.lower())
            start = max(0, idx - 50)
            end = min(len(text), idx + len(query) + 50)
            results.append({
                "file": note.name,
                "snippet": text[start:end]
            })
    return results

@mcp.tool
def create_note(title: str, content: str) -> str:
    """Utwórz nową notatkę Markdown."""
    path = _safe_path(f"{title}.md")
    if path is None:
        return "Niedozwolona ścieżka"
    if path.exists():
        return f"Notatka '{title}' już istnieje"
    NOTES_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return f"Notatka '{title}' została utworzona."

if __name__ == "__main__":
    mcp.run()
