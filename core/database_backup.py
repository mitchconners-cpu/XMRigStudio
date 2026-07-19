"""
core/database.py

XMRigStudio SQLite Persistence Layer.

Stores:
- mining events
- accepted shares
- rejected shares
- jobs
- connection events

Date added: 7-16-2026

[chglog %datetime %database_enabled %database %data]

events
------
id
timestamp
event_type
message

hashrate
---------
id
timestamp
hashrate

shares
------
id
timestamp
accepted
difficulty
latency

sessions
--------
id
started
ended
avg_hashrate
max_hashrate
accepted
rejected
>updated page

"""

from __future__ import annotations


import sqlite3
from pathlib import Path
from datetime import datetime



class Database:


    def __init__(
        self,
        db_path
    ):

        self.path = Path(db_path)


        self.path.parent.mkdir(
            parents=True,
            exist_ok=True
        )


        self.connection = sqlite3.connect(
            self.path,
            check_same_thread=False
        )


        self.create_tables()



    # ==========================================
    # Tables
    # ==========================================


    def create_tables(self):

        cursor = self.connection.cursor()


        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS events
            (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                timestamp TEXT,

                event_type TEXT,

                message TEXT,

                created_at TEXT
            )
            """
        )


        self.connection.commit()



    # ==========================================
    # Insert Event
    # ==========================================


    def add_event(
        self,
        event
    ):


        cursor = self.connection.cursor()


        cursor.execute(
            """
            INSERT INTO events
            (
                timestamp,
                event_type,
                message,
                created_at
            )

            VALUES
            (?, ?, ?, ?)

            """,

            (

                event.get(
                    "time"
                ),

                event.get(
                    "type"
                ),

                event.get(
                    "message"
                ),

                datetime.now().isoformat()

            )

        )


        self.connection.commit()



    # ==========================================
    # Load Events
    # ==========================================


    def get_events(
        self,
        limit=500
    ):


        cursor = self.connection.cursor()


        cursor.execute(
            """
            SELECT
                timestamp,
                event_type,
                message

            FROM events

            ORDER BY id DESC

            LIMIT ?

            """,

            (
                limit,
            )
        )


        rows = cursor.fetchall()


        return list(
            reversed(rows)
        )



    # ==========================================
    # Cleanup
    # ==========================================


    def close(self):

        if self.connection:

            self.connection.close()
