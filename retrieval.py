import sqlite3
import string
from contextlib import closing

from database import search_notes

STOP_WORDS = {"a", "an", "the", "is", "are", "do", "does", "what",
              "how", "why", "i", "in", "of", "to", "and", "my"}

def get_keywords(question):
    keywords = []
    for word in question.lower().split():
        word = word.strip(string.punctuation)
        if word and word not in STOP_WORDS:
            keywords.append(word)
    return keywords

def find_notes(conn, question, limit=2):
    scores = {}
    for word in get_keywords(question):
        for name in search_notes(conn, word):
            scores[name] = scores.get(name, 0) + 1
    ranked = sorted(scores, key=scores.get, reverse=True)
    return ranked[:limit]

if __name__ == "__main__":
    with closing(sqlite3.connect("notes.db")) as conn:
        print(find_notes(conn, "What does a commit do?"))
        print(find_notes(conn, "What is an ArrayList in Java?"))
        print(find_notes(conn, "How do I bake banana bread?"))