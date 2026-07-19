"""
ui/widgets/pool_card.py

Reusable pool information card.

Used for:
- Pool name
- Pool address
- Connection status
- Difficulty
- Ping
- Share statistics

Date Added: 7-15-2026
"""


from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QLabel,
    QSizePolicy
)


from PySide6.QtCore import Qt



class PoolCard(QFrame):


    def __init__(
        self,
        title="Pool",
        parent=None
    ):

        super().__init__(parent)


        self.setObjectName(
            "poolCard"
        )


        self.setMinimumHeight(
            120
        )


        self.setMaximumHeight(
            180
        )


        self.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Fixed
        )



        self.title_label = QLabel(
            title
        )


        self.title_label.setObjectName(
            "poolTitle"
        )


        self.title_label.setAlignment(
            Qt.AlignCenter
        )



        self.pool_label = QLabel(
            "Pool: --"
        )


        self.status_label = QLabel(
            "Status: --"
        )


        self.ping_label = QLabel(
            "Ping: --"
        )


        self.shares_label = QLabel(
            "Shares: --"
        )



        for label in [
            self.pool_label,
            self.status_label,
            self.ping_label,
            self.shares_label
        ]:

            label.setAlignment(
                Qt.AlignCenter
            )

            label.setWordWrap(
                True
            )



        layout = QVBoxLayout(
            self
        )


        layout.setContentsMargins(
            10,
            10,
            10,
            10
        )


        layout.setSpacing(
            5
        )



        layout.addWidget(
            self.title_label
        )


        layout.addWidget(
        self.pool_label
        )


        layout.addWidget(
            self.status_label
        )


        layout.addWidget(
            self.ping_label
        )


        layout.addWidget(
            self.shares_label
        )



    # =====================================
    # Update Methods
    # =====================================


    def set_pool(
        self,
        pool
    ):

        self.pool_label.setText(
            f"Pool: {pool}"
        )



    def set_status(
        self,
        status
    ):

        self.status_label.setText(
            f"Status: {status}"
        )



    def set_ping(
        self,
        ping
    ):

        self.ping_label.setText(
            f"Ping: {ping}"
        )



    def set_shares(
        self,
        accepted,
        rejected
    ):

        self.shares_label.setText(

            f"Shares: {accepted} accepted / {rejected} rejected"

        )
