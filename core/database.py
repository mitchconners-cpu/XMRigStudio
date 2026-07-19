# =====================================================
# core/database.py
#
# XMRigStudio Production Database Layer
#
# Stores:
# - Hashrate history
# - Mining events
# - Dashboard statistics
#
# SQLite backend
#
# Compatible with:
# - MainWindow
# - MinerUpdater
# - MinerEventMonitor
# - EventsPage
#
# Production v3
# =====================================================

from __future__ import annotations

import sqlite3
import threading

from pathlib import Path

from datetime import (
    datetime,
    timedelta,
)


class Database:

    """
    Production SQLite backend.

    Provides:

    - hashrate history
    - mining event history
    - dashboard metrics
    - cleanup utilities
    """

    # =====================================================
    # Init
    # =====================================================

    def __init__(
        self,
        path="data/xmrigstudio.db"
    ):

        self.path = Path(path)

        self.path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.lock = threading.RLock()

        self.connection = sqlite3.connect(
            self.path,
            check_same_thread=False
        )

        self.connection.row_factory = (
            sqlite3.Row
        )

        self._configure()

        self.initialize()

    # =====================================================
    # SQLite Configuration
    # =====================================================

    def _configure(
        self
    ):

        with self.lock:

            cursor = self.connection.cursor()

            cursor.execute(
                "PRAGMA journal_mode=WAL"
            )

            cursor.execute(
                "PRAGMA synchronous=NORMAL"
            )

            cursor.execute(
                "PRAGMA temp_store=MEMORY"
            )

            cursor.execute(
                "PRAGMA foreign_keys=ON"
            )

            self.connection.commit()

    # =====================================================
    # Schema
    # =====================================================

    def initialize(
        self
    ):

        with self.lock:

            cursor = (
                self.connection.cursor()
            )

            # -----------------------------------------
            # Hashrate History
            # -----------------------------------------

            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS
                hashrate_history
                (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,

                    timestamp TEXT NOT NULL,

                    hashrate REAL DEFAULT 0,

                    accepted INTEGER DEFAULT 0,

                    rejected INTEGER DEFAULT 0
                )
                """
            )

            # -----------------------------------------
            # Events
            # -----------------------------------------

            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS
                events
                (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,

                    timestamp TEXT NOT NULL,

                    event_type TEXT,

                    message TEXT
                )
                """
            )

            # -----------------------------------------
            # Indexes
            # -----------------------------------------

            cursor.execute(
                """
                CREATE INDEX IF NOT EXISTS
                idx_hashrate_timestamp

                ON hashrate_history(timestamp)
                """
            )

            cursor.execute(
                """
                CREATE INDEX IF NOT EXISTS
                idx_events_timestamp

                ON events(timestamp)
                """
            )

            self.connection.commit()


    # =====================================================
    # Hashrate Inserts
    # =====================================================

    def add_hashrate(
        self,
        hashrate,
        accepted=0,
        rejected=0
    ):

        with self.lock:

            cursor = (
                self.connection.cursor()
            )

            cursor.execute(
                """
                INSERT INTO
                hashrate_history
                (
                    timestamp,
                    hashrate,
                    accepted,
                    rejected
                )

                VALUES
                (
                    ?,
                    ?,
                    ?,
                    ?
                )
                """,
                (
                    datetime.utcnow().isoformat(),

                    float(
                        hashrate or 0
                    ),

                    int(
                        accepted or 0
                    ),

                    int(
                        rejected or 0
                    )
                )
            )

            self.connection.commit()

    # =====================================================
    # Event Inserts
    # =====================================================

    def add_event(
        self,
        event_type,
        message
    ):

        with self.lock:

            cursor = (
                self.connection.cursor()
            )

            cursor.execute(
                """
                INSERT INTO
                events
                (
                    timestamp,
                    event_type,
                    message
                )

                VALUES
                (
                    ?,
                    ?,
                    ?
                )
                """,
                (
                    datetime.utcnow().isoformat(),
                    event_type,
                    message
                )
            )

            self.connection.commit()

    # =====================================================
    # Hashrate History
    # =====================================================

    def get_history(
        self,
        minutes=60
    ):

        cutoff = (
            datetime.utcnow() -
            timedelta(
                minutes=minutes
            )
        ).isoformat()


        with self.lock:

            cursor = self.connection.cursor()

            cursor.execute(
                """
                SELECT
                    timestamp,
                    hashrate,
                    accepted,
                    rejected

                FROM hashrate_history

                WHERE timestamp >= ?

                ORDER BY timestamp ASC
                """,
                (
                    cutoff,
                )
            )

            return [
                dict(row)
                for row in cursor.fetchall()
            ]


    # =====================================================
    # Event History
    # =====================================================

    def get_events(
        self,
        limit=500
    ):

        with self.lock:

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

            return [
                dict(row)
                for row in cursor.fetchall()
            ]

#
    # =====================================================
    # Average Hashrate
    # =====================================================

    def average_hashrate(
        self,
        minutes=60
    ):

        cutoff = (
            datetime.utcnow() -
            timedelta(
                minutes=minutes)
        ).isoformat()


        with self.lock:

            cursor = self.connection.cursor()

            cursor.execute(
                """
                SELECT
                    AVG(hashrate)

                FROM hashrate_history

                WHERE timestamp >= ?
                """,
                (
                    cutoff,
                )
            )

            result = cursor.fetchone()

            if not result:

                return 0.0

            value = result[0]

            if value is None:

                return 0.0

            return float(value)


    # =====================================================
    # Dashboard Metrics
    # =====================================================

    def dashboard_stats(
        self
    ):

        return {

            "15m":
                self.average_hashrate(
                    15
                ),

            "1h":
                self.average_hashrate(
                    60
                ),

            "12h":
                self.average_hashrate(
                    720
                ),

            "24h":
                self.average_hashrate(
                    1440
                ),
        }

#maintenencw/cleanup

    # =====================================================
    # Cleanup
    # =====================================================

    def cleanup_old_hashrate(
        self,
        days=30
    ):

        cutoff = (
            datetime.utcnow() -
            timedelta(days=days)
        ).isoformat()


        with self.lock:

            cursor = self.connection.cursor()

            cursor.execute(
                """
                DELETE

                FROM hashrate_history

                WHERE timestamp < ?
                """,
                (
                    cutoff,
                )
            )

            self.connection.commit()


    def cleanup_old_events(
        self,
        days=30
    ):

        cutoff = (
            datetime.utcnow() -
            timedelta(days=days)
        ).isoformat()


        with self.lock:

            cursor = self.connection.cursor()

            cursor.execute(
                """
                DELETE

                FROM events

                WHERE timestamp < ?
                """,
                (
                    cutoff,
                )
            )

            self.connection.commit()


    # =====================================================
    # Maintenance
    # =====================================================

    def optimize(
        self
    ):

        with self.lock:

            cursor = self.connection.cursor()

            cursor.execute(
                "VACUUM"
            )

            cursor.execute(
                "ANALYZE"
            )

            self.connection.commit()


    # =====================================================
    # Close
    # =====================================================

    def close(
        self
    ):

        with self.lock:

            try:

                self.connection.commit()

            except Exception:

                pass


            try:

                self.connection.close()

            except Exception:

                pass
