import sqlite3
import json
import os
from contextlib import closing
from datetime import datetime, timezone
from uuid import uuid4

def connect():
    db = sqlite3.connect(os.getenv("CONSULTIQ_DB", "assessments.sqlite3"), timeout=10)
    db.row_factory = sqlite3.Row
    db.execute("CREATE TABLE IF NOT EXISTS assessments (id TEXT PRIMARY KEY, created_at TEXT NOT NULL, payload TEXT NOT NULL)")
    return db

def save(payload):
    item = dict(id=str(uuid4()), created_at=datetime.now(timezone.utc).isoformat(), **payload)
    with closing(connect()) as db, db:
        db.execute("INSERT INTO assessments VALUES (?, ?, ?)", (item["id"], item["created_at"], json.dumps(item)))
    return item

def list_recent(limit=50):
    with closing(connect()) as db:
        rows = db.execute("SELECT payload FROM assessments ORDER BY created_at DESC LIMIT ?", (limit,)).fetchall()
    return [json.loads(r["payload"]) for r in rows]
