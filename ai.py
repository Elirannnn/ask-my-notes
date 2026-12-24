import sqlite3
from contextlib import closing

import ollama

from database import get_note
from retrieval import find_notes

MODEL = "llama3.2"

SYSTEM_PROMPT = """You answer questions using only the notes provided.
If the notes don't contain the answer, say: I don't know based on your notes.
Keep your answer to 1-3 sentences."""

def build_prompt(conn, question, names):
    parts = []
    for name in names:
        content = get_note(conn, name)
        parts.append(f"[{name}]\n{content}")
    notes_text = "\n\n".join(parts)
    return f"Notes:\n{notes_text}\n\nQuestion: {question}"

def ask_model(prompt):
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
        options={"temperature": 0},
    )
    return response.message.content

def answer_question(conn, question):
    names = find_notes(conn, question)
    if not names:
        return {"answer": "I couldn't find any notes about that.", "sources": []}
    prompt = build_prompt(conn, question, names)
    return {"answer": ask_model(prompt), "sources": names}

if __name__ == "__main__":
    with closing(sqlite3.connect("notes.db")) as conn:
        print(answer_question(conn, "What does a commit do?"))
        print(answer_question(conn, "How do I bake banana bread?"))
        print(answer_question(conn, "Who invented Java?"))