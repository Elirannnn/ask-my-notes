import sqlite3
from contextlib import closing
from pydantic import BaseModel, Field
from ai import answer_question
from fastapi import FastAPI, HTTPException
from database import get_note, search_notes

app = FastAPI(title="Ask My Notes")

class AskRequest(BaseModel):
    question: str = Field(min_length=1, max_length=500)

@app.get("/search")
def search(word: str):
    with closing(sqlite3.connect("notes.db")) as conn:
        results = search_notes(conn, word)
    return {"word": word, "results": results}

@app.get("/notes/{name}")
def read_note(name: str):
    with closing(sqlite3.connect("notes.db")) as conn:
        content = get_note(conn, name)
    if content is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"name": name, "content": content}

@app.post("/ask")
def ask(request: AskRequest):
    with closing(sqlite3.connect("notes.db")) as conn:
        try:
            return answer_question(conn, request.question)
        except ConnectionError:
            raise HTTPException(status_code=503, detail="The AI model isn't running")