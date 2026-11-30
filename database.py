"""
SQLite persistence for analysis history.

Creates and manages a local `truthlens.db` file in the project folder.
"""

from __future__ import annotations

import sqlite3
from datetime import datetime
from pathlib import Path
from typing import List, Dict

DB_PATH = Path(__file__).resolve().parent / "truthlens.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    """Create the analyses table if it doesn't exist."""
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS analyses (
            id TEXT PRIMARY KEY,
            timestamp TEXT NOT NULL,
            type TEXT NOT NULL,
            input_data TEXT NOT NULL,
            verdict TEXT NOT NULL,
            confidence REAL NOT NULL,
            risk TEXT NOT NULL,
            model_used TEXT,
            details TEXT
        )
        """
    )
    conn.commit()
    conn.close()


def save_analysis(record: Dict) -> None:
    """Insert or replace an analysis record."""
    conn = get_connection()
    conn.execute(
        """
        INSERT OR REPLACE INTO analyses
        (id, timestamp, type, input_data, verdict, confidence, risk, model_used, details)
        VALUES (:id, :timestamp, :type, :input_data, :verdict, :confidence, :risk, :model_used, :details)
        """,
        record,
    )
    conn.commit()
    conn.close()


def get_all_analyses(limit: int = 100) -> List[Dict]:
    """Return the most recent analyses, newest first."""
    conn = get_connection()
    rows = conn.execute(
        """
        SELECT * FROM analyses ORDER BY timestamp DESC LIMIT ?
        """,
        (limit,),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]
