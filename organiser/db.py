import sqlite3
from pathlib import Path

DB_PATH = Path("organiser.db")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, raw_text TEXT, summary TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
    conn.execute("CREATE TABLE IF NOT EXISTS actions (id INTEGER PRIMARY KEY AUTOINCREMENT, note_id INTEGER, task TEXT, owner TEXT, due_date TEXT, project TEXT, priority INTEGER DEFAULT 0, done INTEGER DEFAULT 0)")
    conn.commit()
    conn.close()


def save_note(raw_text, result):
    init_db()
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("INSERT INTO notes (raw_text, summary) VALUES (?, ?)",
                (raw_text, result.get("summary", "")))
    note_id = cur.lastrowid
    for a in result.get("actions", []):
        cur.execute("INSERT INTO actions (note_id, task, owner, due_date, project, priority) VALUES (?, ?, ?, ?, ?, ?)",
                    (note_id, a.get("task"), a.get("owner"), a.get("due_date"), a.get("project", "General"), a.get("priority", 0)))
    conn.commit()
    conn.close()
    return note_id


def get_all_actions():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT * FROM actions ORDER BY priority DESC, due_date ASC").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def toggle_done(action_id, done):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("UPDATE actions SET done = ? WHERE id = ?",
                 (1 if done else 0, action_id))
    conn.commit()
    conn.close()


def clear_all():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DELETE FROM actions")
    conn.execute("DELETE FROM notes")
    conn.commit()
    conn.close()


def delete_actions(action_ids):
    if not action_ids:
        return
    conn = sqlite3.connect(DB_PATH)
    conn.executemany("DELETE FROM actions WHERE id = ?",
                     [(i,) for i in action_ids])
    conn.commit()
    conn.close()


def update_priority(action_id, new_priority):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("UPDATE actions SET priority = ? WHERE id = ?",
                 (int(new_priority), action_id))
    conn.commit()
    conn.close()


def update_owner(action_id, new_owner):
    conn = sqlite3.connect(DB_PATH)
    owner = new_owner.strip() if new_owner and new_owner.strip() else None
    conn.execute("UPDATE actions SET owner = ? WHERE id = ?",
                 (owner, action_id))
    conn.commit()
    conn.close()


def update_due_date(action_id, new_due_date):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("UPDATE actions SET due_date = ? WHERE id = ?",
                 (new_due_date, action_id))
    conn.commit()
    conn.close()


def get_all_notes():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def delete_note(note_id):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("DELETE FROM actions WHERE note_id = ?", (note_id,))
    conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
    conn.commit()
    conn.close()
