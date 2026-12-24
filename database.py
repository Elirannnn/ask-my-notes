def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            name TEXT PRIMARY KEY,
            content TEXT NOT NULL
        )
    """)

def save_note(conn, name, content):
    conn.execute(
        "INSERT OR REPLACE INTO notes (name, content) VALUES (?, ?)",
        (name, content),
    )
    conn.commit()

def search_notes(conn, word):
    rows = conn.execute(
        "SELECT name FROM notes WHERE content LIKE ? ORDER BY name",
        (f"%{word}%",),
    )
    results = []
    for row in rows:
        results.append(row[0])
    return results

def get_note(conn, name):
    row = conn.execute(
        "SELECT content FROM notes WHERE name = ?",
        (name,),
    ).fetchone()
    if row is None:
        return None
    return row[0]