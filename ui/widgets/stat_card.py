"""
ui/widgets/stat_card.py

Reusable metric/stat display card.

Used for:
- Hashrate
- Accepted shares
- Rejected shares
- Uptime
- Ping
- CPU load
- Any dashboard metric

Date: 7-15-2026
"""

from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QLabel
)

from PySide6.QtCore import Qt



class StatCard(QFrame):

    def __init__(
        self,
        title,
        value="--",
        parent=None
    ):

        super().__init__(parent)


        self.title_label = QLabel(
            title
        )


        self.value_label = QLabel(
            str(value)
        )


        self.title_label.setAlignment(
            Qt.AlignCenter
        )


        self.value_label.setAlignment(
            Qt.AlignCenter
        )


        layout = QVBoxLayout()


        layout.addWidget(
            self.title_label
        )


        layout.addWidget(
            self.value_label
        )


        self.setLayout(
            layout
        )


        self.setMinimumHeight(
            90
        )


    def set_value(
        self,
        value
    ):

        self.value_label.setText(
            str(value)
        )
