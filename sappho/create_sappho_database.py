#!/usr/bin/env python3
"""
Create the Sappho database for ClassicsViewer.

Perseus and First1KGreek have no text of Sappho. This module adds the fragments
from The Digital Sappho (CC BY-SA 4.0). Sources, licences and known limits are
in README.md; the data is in data/*.json.

Usage:
  python3 create_sappho_database.py
"""

import json
import sqlite3
import sys
import unicodedata
import zipfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPT_DIR.parent))
from shared.database_schema import create_schema  # noqa: E402

DATA_DIR = SCRIPT_DIR / "data"
DB_PATH = SCRIPT_DIR / "sappho_texts.db"
ZIP_PATH = SCRIPT_DIR / "sappho_texts.db.zip"

TEXT_FILE = "greek_text.json"
# Each translator becomes a page of its own in the apps. Delete a file from this
# list to leave that translation out.
TRANSLATION_FILES = ["translation_cox_1924.json", "translation_claude_opus_5_6.json"]

AUTHOR_ID = "tlg0009"
WORK_ID = "tlg0009.tlg001"
DESCRIPTION = (
    "Greek text: The Digital Sappho, ed. Heather Waddell (2018), digitalsappho.org, "
    "CC BY-SA 4.0; reformatted into numbered lines, notes left out. "
    "English: E. M. Cox (1924), and unreviewed AI translations by Claude Opus 5.6."
)


# Editorial signs: dot below (doubtful letter), brackets, daggers, quotes, stanza mark.
# Elision is written with U+02BC and stays. U+2019 is a closing quote, or marks a
# dropped first vowel in two words ("’πιλάθε"), which then lose the mark.
EDITORIAL_SIGNS = set("\u0323[]⟨⟩{}†()‘’“”⊗")


def index_form(word):
    """Return a word as it goes into the words table, without editorial signs.

    The apps match that table against dictionary forms to find occurrences, so
    "ἐπ[ὶ" has to be stored as "ἐπὶ". The displayed line keeps all its signs. A
    token made only of signs stays as it is, to keep the word positions right.
    """
    letters = "".join(ch for ch in unicodedata.normalize("NFD", word) if ch not in EDITORIAL_SIGNS)
    return unicodedata.normalize("NFC", letters) or word


def load(name):
    with open(DATA_DIR / name, encoding="utf-8") as f:
        return json.load(f)


def insert_text(cursor, sections):
    """Insert every section as a book. Returns {label: (book_id, set of line numbers)}."""
    books = {}
    for number, section in enumerate(sections, 1):
        label = section["label"]
        if label in books:
            raise ValueError(f"duplicate section label: {label}")
        book_id = f"{WORK_ID}.{number:03d}"
        line_numbers = [line[0] for line in section["lines"]]
        last = max(line_numbers)
        cursor.execute("INSERT INTO books VALUES (?, ?, ?, ?, ?, ?, ?)",
                       (book_id, WORK_ID, number, label, min(line_numbers), last, last))
        for sequence, (line_number, text, speaker) in enumerate(section["lines"], 1):
            if unicodedata.normalize("NFC", text) != text:
                raise ValueError(f"text is not NFC: {label}, line {line_number}")
            cursor.execute(
                "INSERT INTO text_lines (book_id, line_number, sequence_number, line_text, speaker) "
                "VALUES (?, ?, ?, ?, ?)", (book_id, line_number, sequence, text, speaker))
            cursor.executemany(
                "INSERT INTO words (word, book_id, line_number, sequence_number, word_position) "
                "VALUES (?, ?, ?, ?, ?)",
                [(index_form(word), book_id, line_number, sequence, position)
                 for position, word in enumerate(text.split(), 1)])
        books[label] = (book_id, set(line_numbers))
    return books


def insert_translation(cursor, translation, books):
    for section in translation["sections"]:
        label = section["label"]
        book_id, line_numbers = books[label]
        for sequence, (start, end, text) in enumerate(section["segments"], 1):
            if start not in line_numbers or end not in line_numbers or end < start:
                raise ValueError(f"{translation['translator']}: {label} has no lines {start}-{end}")
            cursor.execute(
                "INSERT INTO translation_segments "
                "(book_id, start_line, end_line, sequence_number, translation_text, translator) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (book_id, start, end, sequence, text, translation["translator"]))
            segment_id = cursor.lastrowid
            cursor.executemany(
                "INSERT INTO translation_lookup (book_id, line_number, segment_id) VALUES (?, ?, ?)",
                [(book_id, n, segment_id) for n in sorted(line_numbers) if start <= n <= end])


def main():
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = sqlite3.connect(DB_PATH)
    create_schema(conn)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO authors VALUES (?, ?, ?, ?, ?)", (AUTHOR_ID, "Sappho", None, "greek", 1))
    cursor.execute("INSERT INTO works VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                   (WORK_ID, AUTHOR_ID, "Fragments", None, "Fragments", "text",
                    f"urn:cts:greekLit:{WORK_ID}", DESCRIPTION))

    books = insert_text(cursor, load(TEXT_FILE)["sections"])
    for name in TRANSLATION_FILES:
        insert_translation(cursor, load(name), books)
    conn.commit()

    for table in ("books", "text_lines", "words", "translation_segments", "translation_lookup"):
        print(f"  {table}: {cursor.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0]:,}")
    problems = cursor.execute("PRAGMA foreign_key_check").fetchall()
    if problems:
        raise RuntimeError(f"foreign key violations: {problems[:5]}")
    conn.close()

    print(f"Compressing database to {ZIP_PATH}")
    with zipfile.ZipFile(ZIP_PATH, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        z.write(DB_PATH, DB_PATH.name)
    print("Database creation complete")


if __name__ == "__main__":
    main()
