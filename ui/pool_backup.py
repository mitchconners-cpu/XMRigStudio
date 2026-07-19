"""
ui/pool.py

XMRigStudio Production Pool Monitor.

Displays:
- Pool address
- Pool IP
- Algorithm
- Difficulty
- Ping
- Accepted shares
- Rejected shares
- Connection uptime

Date: 7-15-2026
"""


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QGroupBox,
    QFormLayout,
    QSizePolicy,
)

from PySide6.QtCore import Qt



class PoolPage(QWidget):


    def __init__(
        self,
        updater,
        parent=None
    ):

        super().__init__(parent)


        self.updater = updater


        self.setup_ui()

        self.connect_signals()



    # =================================================
    # UI
    # =================================================


    def setup_ui(self):


        layout = QVBoxLayout()


        layout.setContentsMargins(
            20,
            20,
            20,
            20
        )


        layout.setSpacing(
            15
        )



        title = QLabel(
            "Pool Information"
        )


        title.setAlignment(
            Qt.AlignCenter
        )


        title.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Fixed
        )


        layout.addWidget(
            title
        )



        pool_box = QGroupBox(
            "Current Pool"
        )


        pool_box.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Fixed
        )



        form = QFormLayout()


        form.setContentsMargins(
            15,
            15,
            15,
            15
        )


        form.setSpacing(
            10
        )



        self.pool_label = QLabel(
            "-"
        )


        self.pool_label.setWordWrap(
            True
        )


        self.ip_label = QLabel(
            "-"
        )


        self.algorithm_label = QLabel(
            "-"
        )


        self.diff_label = QLabel(
            "-"
        )


        self.ping_label = QLabel(
            "-"
        )


        self.accepted_label = QLabel(
            "-"
        )


        self.rejected_label = QLabel(
            "-"
        )


        self.uptime_label = QLabel(
            "-"
        )



        fields = [

            (
                "Pool:",
                self.pool_label
            ),

            (
                "IP:",
                self.ip_label
            ),

            (
                "Algorithm:",
                self.algorithm_label
            ),

            (
                "Difficulty:",
                self.diff_label
            ),

            (
                "Ping:",
                self.ping_label
            ),

            (
                "Accepted:",
                self.accepted_label
            ),

            (
                "Rejected:",
                self.rejected_label
            ),

            (
                "Connection Uptime:",
                self.uptime_label
            ),

        ]



        for label, widget in fields:

            form.addRow(
                label,
                widget
            )



        pool_box.setLayout(
            form
        )


        layout.addWidget(
            pool_box
        )



        # keeps content from stretching vertically
        layout.addStretch()



        self.setLayout(
            layout
        )



    # =================================================
    # Signals
    # =================================================


    def connect_signals(self):


        if self.updater:


            self.updater.pool_updated.connect(
                self.update_pool
            )



    # =================================================
    # Update Data
    # =================================================


    def update_pool(
        self,
        data
    ):


        if not isinstance(
            data,
            dict
        ):

            return



        self.pool_label.setText(

            str(
                data.get(
                    "pool",
                    "-"
                )
            )

        )



        self.ip_label.setText(

            str(
                data.get(
                    "ip",
                    "-"
                )
            )

        )



        self.algorithm_label.setText(

            str(
                data.get(
                    "algo",
                    "-"
                )
            )

        )



        self.diff_label.setText(

            str(
                data.get(
                    "diff",
                    "-"
                )
            )

        )



        self.ping_label.setText(

            f"{data.get('ping',0)} ms"

        )



        self.accepted_label.setText(

            str(
                data.get(
                    "accepted",
                    0
                )
            )

        )



        self.rejected_label.setText(

            str(
                data.get(
                    "rejected",
                    0
                )
            )

        )



        self.uptime_label.setText(

            self.format_time(

                data.get(
                    "uptime",
                    0
                )

            )

        )



    # =================================================
    # Helpers
    # =================================================


    def format_time(
        self,
        seconds
    ):


        try:

            seconds = int(seconds)


        except Exception:

            return "--:--:--"



        hours = seconds // 3600


        minutes = (
            seconds % 3600
        ) // 60


        secs = (
            seconds % 60
        )


        return (

            f"{hours:02}:"
            f"{minutes:02}:"
            f"{secs:02}"

        )
