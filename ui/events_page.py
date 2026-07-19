"""
ui/events_page.py

XMRigStudio Production Mining Events Viewer.

Displays:
- New jobs
- Accepted shares
- Rejected shares
- Pool errors
- Connection events

Supports:
- Live MinerEventMonitor updates
- SQLite event history
- Safe Qt data conversion
- Database schema compatibility

Date: 7-16-2026
"""

from __future__ import annotations


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
)


from PySide6.QtCore import Qt



class EventsPage(QWidget):


    MAX_ROWS = 500



    def __init__(
        self,
        database=None,
        parent=None
    ):

        super().__init__(parent)


        self.database = database


        self.setup_ui()


        self.load_history()



    # =====================================================
    # UI Setup
    # =====================================================


    def setup_ui(self):


        layout = QVBoxLayout(
            self
        )


        header = QHBoxLayout()


        title = QLabel(
            "Mining Event History"
        )


        title.setObjectName(
            "sectionTitle"
        )


        header.addWidget(
            title
        )


        header.addStretch()



        self.clear_button = QPushButton(
            "Clear View"
        )


        self.clear_button.clicked.connect(
            self.clear_events
        )


        header.addWidget(
            self.clear_button
        )


        layout.addLayout(
            header
        )



        self.status_label = QLabel(
            "Waiting for mining events..."
        )


        layout.addWidget(
            self.status_label
        )



        self.table = QTableWidget()


        self.table.setColumnCount(
            3
        )


        self.table.setHorizontalHeaderLabels(
            [
                "Time",
                "Type",
                "Event"
            ]
        )


        header = self.table.horizontalHeader()


        header.setSectionResizeMode(
            0,
            QHeaderView.ResizeToContents
        )


        header.setSectionResizeMode(
            1,
            QHeaderView.ResizeToContents
        )


        header.setSectionResizeMode(
            2,
            QHeaderView.Stretch
        )


        self.table.setAlternatingRowColors(
            True
        )


        self.table.setEditTriggers(
            QTableWidget.NoEditTriggers
        )


        layout.addWidget(
            self.table
        )



    # =====================================================
    # Live Event Receiver
    # =====================================================


    def add_event(
        self,
        event
    ):


        if not isinstance(
            event,
            dict
        ):

            return



        timestamp = str(
            event.get(
                "time",
                ""
            )
        )


        event_type = str(
            event.get(
                "type",
                "unknown"
            )
        )


        message = str(
            event.get(
                "message",
                ""
            )
        )


        self.insert_event(

            timestamp,

            event_type,

            message

        )



        self.status_label.setText(
            "Live mining events received"
        )



    # =====================================================
    # Insert Row
    # =====================================================


    def insert_event(
        self,
        timestamp,
        event_type,
        message
    ):


        row = self.table.rowCount()


        self.table.insertRow(
            row
        )


        values = [

            str(timestamp),

            str(event_type),

            str(message)

        ]



        for column, value in enumerate(values):


            self.table.setItem(

                row,

                column,

                QTableWidgetItem(
                    value
                )

            )



        if self.table.rowCount() > self.MAX_ROWS:


            self.table.removeRow(
                0
            )



        self.table.scrollToBottom()



    # =====================================================
    # SQLite History Loader
    # =====================================================


    def load_history(self):


        if not self.database:


            self.status_label.setText(
                "Database unavailable"
            )

            return



        try:


            cursor = (
                self.database.connection.cursor()
            )


            cursor.execute(
                """
                SELECT
                    *
                FROM events
                ORDER BY id DESC
                LIMIT 500
                """
            )


            rows = cursor.fetchall()



            if not rows:


                self.status_label.setText(
                    "No mining events recorded yet"
                )

                return



            columns = [

                description[0]

                for description

                in cursor.description

            ]



            for row in reversed(rows):


                record = dict(

                    zip(

                        columns,

                        row

                    )

                )



                timestamp = str(

                    record.get(

                        "timestamp",

                        record.get(
                            "time",
                            ""
                        )

                    )

                )


                event_type = str(

                    record.get(

                        "event_type",

                        record.get(
                            "type",
                            "unknown"
                        )

                    )

                )


                message = str(

                    record.get(

                        "message",

                        record.get(
                            "data",
                            ""
                        )

                    )

                )



                self.insert_event(

                    timestamp,

                    event_type,

                    message

                )



            self.status_label.setText(

                f"Loaded {len(rows)} events"

            )



        except Exception as exc:


            print(
                "Event history load failed:",
                exc
            )


            self.status_label.setText(

                "Database event history unavailable"

            )



    # =====================================================
    # Clear Display
    # =====================================================


    def clear_events(self):


        self.table.setRowCount(
            0
        )


        self.status_label.setText(
            "Event display cleared"
        )
