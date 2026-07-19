"""
core/database.py

XMRigStudio Production Database Layer.

Responsibilities:
- SQLite database management
- Miner statistics storage
- Hashrate history storage
- Persistent application data

Date added: 7-16-2026
"""

from __future__ import annotations

import sqlite3
import threading
from pathlib import Path
from datetime import datetime


class Database:
    """
    Thread-safe SQLite database wrapper.
    """

    def __init__(self, db_path: str | None = None):

        if db_path is None:
            base = Path.home() / ".xmrigstudio"
            base.mkdir(
                parents=True,
                exist_ok=True
            )

            db_path = base / "xmrigstudio.db"

        self.db_path = str(db_path)

        self.lock = threading.Lock()

        self.initialize()


    def connect(self):
        """
        Create SQLite connection.
        """

        return sqlite3.connect(
            self.db_path,
            check_same_thread=False
        )


    def initialize(self):
        """
        Create database tables.
        """

        with self.lock:

            conn = self.connect()
            cursor = conn.cursor()


            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS hashrate_history
                (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    hashrate REAL DEFAULT 0,
                    cpu_usage REAL DEFAULT 0,
                    temperature REAL DEFAULT 0
                )
                """
            )


            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS miner_events
                (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    event TEXT NOT NULL
                )
                """
            )


            conn.commit()
            conn.close()



    def insert_hashrate(
        self,
        hashrate: float,
        cpu_usage: float = 0,
        temperature: float = 0
    ):
        """
        Store hashrate sample.
        """

        with self.lock:

            conn = self.connect()

            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO hashrate_history
                (
                    timestamp,
                    hashrate,
                    cpu_usage,
                    temperature
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    datetime.utcnow().isoformat(),
                    hashrate,
                    cpu_usage,
                    temperature
                )
            )


            conn.commit()
            conn.close()



    def get_hashrate_history(
        self,
        limit: int = 100
    ):
        """
        Return recent hashrate samples.
        """

        with self.lock:

            conn = self.connect()

            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT
                    timestamp,
                    hashrate,
                    cpu_usage,
                    temperature

                FROM hashrate_history

                ORDER BY id DESC

                LIMIT ?
                """,
                (limit,)
            )

            rows = cursor.fetchall()

            conn.close()

            return rows[::-1]



    def add_event(
        self,
        event: str
    ):
        """
        Store application event.
        """

        with self.lock:

            conn = self.connect()

            cursor = conn.cursor()

            cursor.execute(
                """
                INSERT INTO miner_events
                (
                    timestamp,
                    event
                )

                VALUES (?, ?)
                """,
                (
                    datetime.utcnow().isoformat(),
                    event
                )
            )

            conn.commit()
            conn.close()
