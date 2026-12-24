from pathlib import Path

def load_notes(folder):
    notes = {}
    for path in Path(folder).glob("*.txt"):
        notes[path.name] = path.read_text(encoding="utf-8")
    return notes

def search_notes(notes, word):
    results = []
    for name, text in notes.items():
        if word.lower() in text.lower():
            results.append(name)
    return results

notes = load_notes("notes")
print(search_notes(notes, "commit"))
print(search_notes(notes, "JAVA"))
print(search_notes(notes, "banana"))