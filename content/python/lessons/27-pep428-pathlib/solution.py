from pathlib import Path


def save_note(folder, name, text):
    path = Path(folder) / f"{name}.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def read_note(folder, name):
    path = Path(folder) / f"{name}.txt"
    return path.read_text(encoding="utf-8") if path.exists() else None
