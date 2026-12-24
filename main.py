from pathlib import Path

import sqlite3
from database import create_table, save_note, search_notes, get_note

def load_notes(folder):
    notes = {}
    for path in Path(folder).glob("*.txt"):
        notes[path.name] = path.read_text(encoding="utf-8")
    return notes

conn = sqlite3.connect("notes.db")
create_table(conn)

for name, text in load_notes("notes").items():
    save_note(conn, name, text)

print(search_notes(conn, "commit"))
print(search_notes(conn, "JAVA"))
print(search_notes(conn, "banana"))
print(get_note(conn, "git.txt"))
print(get_note(conn, "missing.txt"))
conn.close()

notes = load_notes("notes")