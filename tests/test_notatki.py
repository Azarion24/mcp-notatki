import pytest

import notatki_mcp


@pytest.fixture
def notes_dir(tmp_path, monkeypatch):
    """Tymczasowy katalog notatek z sekretem leżącym piętro wyżej."""
    notes = tmp_path / "notatki"
    notes.mkdir()
    (notes / "zakupy.md").write_text("# Zakupy\n\n- mleko\n- chleb", encoding="utf-8")
    (notes / "praca.md").write_text("# Praca\n\nSpotkanie o 10:00", encoding="utf-8")
    (notes / "nie_notatka.txt").write_text("to nie jest notatka", encoding="utf-8")
    (tmp_path / "sekret.md").write_text("tajne", encoding="utf-8")
    monkeypatch.setattr(notatki_mcp, "NOTES_DIR", notes.resolve())
    return notes


def test_list_notes_only_markdown(notes_dir):
    assert notatki_mcp.list_notes() == ["praca.md", "zakupy.md"]


def test_list_notes_missing_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(notatki_mcp, "NOTES_DIR", tmp_path / "brak")
    assert notatki_mcp.list_notes() == []


def test_read_note(notes_dir):
    assert notatki_mcp.read_note("zakupy.md").startswith("# Zakupy")


def test_read_note_missing(notes_dir):
    assert notatki_mcp.read_note("brak.md") == "Nie znaleziono notatki: brak.md"


def test_read_note_rejects_non_markdown(notes_dir):
    assert "Nie znaleziono" in notatki_mcp.read_note("nie_notatka.txt")


@pytest.mark.parametrize("filename", ["../sekret.md", "../../sekret.md", "/etc/passwd.md"])
def test_read_note_blocks_path_traversal(notes_dir, filename):
    assert notatki_mcp.read_note(filename) == "Niedozwolona ścieżka"


def test_search_notes(notes_dir):
    results = notatki_mcp.search_notes("MLEKO")
    assert [r["file"] for r in results] == ["zakupy.md"]
    assert "mleko" in results[0]["snippet"]


def test_search_notes_no_match(notes_dir):
    assert notatki_mcp.search_notes("tajne") == []


def test_create_note(notes_dir):
    assert notatki_mcp.create_note("plan", "# Plan") == "Notatka 'plan' została utworzona."
    assert (notes_dir / "plan.md").read_text(encoding="utf-8") == "# Plan"


def test_create_note_existing(notes_dir):
    assert notatki_mcp.create_note("zakupy", "nadpisz") == "Notatka 'zakupy' już istnieje"
    assert "mleko" in (notes_dir / "zakupy.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("title", ["../sekret", "../../hack", "podfolder/notatka"])
def test_create_note_blocks_path_traversal(notes_dir, title):
    assert notatki_mcp.create_note(title, "x") == "Niedozwolona ścieżka"
    assert (notes_dir.parent / "sekret.md").read_text(encoding="utf-8") == "tajne"
