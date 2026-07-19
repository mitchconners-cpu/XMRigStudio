"""
ui/events_page.py

XMRigStudio Mining Events Viewer.

Displays:
- accepted shares
- rejected shares
- new jobs
- pool events

Date added: 7-16-2026

[chglog]


"""

from __future__ import annotations


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem,
    QPushButton
)


from PySide6.QtCore import Qt



class EventsPage(QWidget):


    def __init__(
        self,
        parent=None
    ):

        super().__init__(parent)


        self.layout = QVBoxLayout(
            self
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


        self.table.horizontalHeader().setStretchLastSection(
            True
        )


        self.layout.addWidget(
            self.table
        )


        self.clear_button = QPushButton(
            "Clear Events"
        )


        self.clear_button.clicked.connect(
            self.clear_events
        )


        self.layout.addWidget(
            self.clear_button
        )



    def add_event(
        self,
        event
    ):


        row = self.table.rowCount()


        self.table.insertRow(
            row
        )


        self.table.setItem(
            row,
            0,
            QTableWidgetItem(
                event.get(
                    "time",
                    ""
                )
            )
        )


        self.table.setItem(
            row,
            1,
            QTableWidgetItem(
                event.get(
                    "type",
                    ""
                )
            )
        )


        self.table.setItem(
            row,
            2,
            QTableWidgetItem(
                event.get(
                    "message",
                    ""
                )
            )
        )


        self.table.scrollToBottom()



    def clear_events(self):

        self.table.setRowCount(
            0
        )
