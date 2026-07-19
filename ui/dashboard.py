"""
ui/dashboard.py

XMRigStudio Production Dashboard v2.

Displays:
- Miner status
- Current hashrate
- Highest hashrate
- Accepted shares
- Rejected shares
- Pool connection
- Ping
- CPU information
- System load
- Uptime

Date: 7-15-2026
"""

from __future__ import annotations


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QGroupBox
)

from PySide6.QtCore import Qt


from ui.widgets.stat_card import StatCard



class Dashboard(QWidget):


    def __init__(
        self,
        updater,
        miner=None,
        parent=None
    ):

        super().__init__(parent)


        self.updater = updater

        self.miner = miner


        self.setup_ui()

        self.connect_signals()



    # =====================================================
    # UI
    # =====================================================


    def setup_ui(self):

        layout = QVBoxLayout()


        title = QLabel(
            "XMRigStudio Dashboard"
        )

        title.setAlignment(
            Qt.AlignCenter
        )

        layout.addWidget(
            title
        )


        # -------------------------------
        # Status
        # -------------------------------

        self.status_label = QLabel(
            "Waiting for miner..."
        )

        self.status_label.setAlignment(
            Qt.AlignCenter
        )

        layout.addWidget(
            self.status_label
        )


        # -------------------------------
        # Stats Cards Row 1
        # -------------------------------

        row1 = QHBoxLayout()


        self.hashrate_card = StatCard(
            "Hashrate",
            "0 H/s"
        )


        self.best_card = StatCard(
            "Best Hashrate",
            "0 H/s"
        )


        self.uptime_card = StatCard(
            "Uptime",
            "--"
        )


        row1.addWidget(
            self.hashrate_card
        )

        row1.addWidget(
            self.best_card
        )

        row1.addWidget(
            self.uptime_card
        )


        layout.addLayout(
            row1
        )



        # -------------------------------
        # Stats Cards Row 2
        # -------------------------------


        row2 = QHBoxLayout()


        self.accepted_card = StatCard(
            "Accepted",
            "0"
        )


        self.rejected_card = StatCard(
            "Rejected",
            "0"
        )


        self.ping_card = StatCard(
            "Ping",
            "-- ms"
        )


        row2.addWidget(
            self.accepted_card
        )


        row2.addWidget(
            self.rejected_card
        )


        row2.addWidget(
            self.ping_card
        )


        layout.addLayout(
            row2
        )



        # -------------------------------
        # Pool
        # -------------------------------


        pool_box = QGroupBox(
            "Pool Connection"
        )


        pool_layout = QVBoxLayout()


        self.pool_label = QLabel(
            "Pool: --"
        )


        pool_layout.addWidget(
            self.pool_label
        )


        pool_box.setLayout(
            pool_layout
        )


        layout.addWidget(
            pool_box
        )



        # -------------------------------
        # CPU
        # -------------------------------


        cpu_box = QGroupBox(
            "CPU"
        )


        cpu_layout = QVBoxLayout()


        self.cpu_label = QLabel(
            "CPU: --"
        )


        self.load_label = QLabel(
            "Load: --"
        )


        cpu_layout.addWidget(
            self.cpu_label
        )


        cpu_layout.addWidget(
            self.load_label
        )


        cpu_box.setLayout(
            cpu_layout
        )


        layout.addWidget(
            cpu_box
        )


        self.setLayout(
            layout
        )



    # =====================================================
    # Signals
    # =====================================================


    def connect_signals(self):


        if not self.updater:

            return


        self.updater.summary_updated.connect(
            self.update_summary
        )


        self.updater.pool_updated.connect(
            self.update_pool
        )


        self.updater.cpu_updated.connect(
            self.update_cpu
        )


        self.updater.status_updated.connect(
            self.update_status
        )



    # =====================================================
    # Helpers
    # =====================================================


    def format_uptime(
        self,
        seconds
    ):

        try:

            seconds = int(seconds)

            hours = seconds // 3600

            minutes = (
                seconds % 3600
            ) // 60

            secs = seconds % 60


            return (
                f"{hours}h "
                f"{minutes}m "
                f"{secs}s"
            )

        except Exception:

            return "--"



    # =====================================================
    # Updates
    # =====================================================


    def update_status(
        self,
        text
    ):

        self.status_label.setText(
            str(text)
        )



    def update_summary(
        self,
        data
    ):

        try:

            # Hashrate

            hashrate = data.get(
                "hashrate",
                {}
            )


            current = (
                hashrate
                .get(
                    "total",
                    [0]
                )[0]
            )


            highest = hashrate.get(
                "highest",
                0
            )


            self.hashrate_card.set_value(
                f"{current:.2f} H/s"
            )


            self.best_card.set_value(
                f"{highest:.2f} H/s"
            )



            # Shares

            results = data.get(
                "results",
                {}
            )


            self.accepted_card.set_value(
                results.get(
                    "shares_good",
                    0
                )
            )


            self.rejected_card.set_value(
                results.get(
                    "shares_failed",
                    0
                )
            )



            # Ping

            connection = data.get(
                "connection",
                {}
            )


            self.ping_card.set_value(
                f"{connection.get('ping',0)} ms"
            )



            # Pool

            pool = connection.get(
                "pool",
                "--"
            )


            self.pool_label.setText(
                f"Pool: {pool}"
            )



            # CPU

            cpu = data.get(
                "cpu",
                {}
            )


            self.cpu_label.setText(
                f"{cpu.get('brand','Unknown')} | "
                f"{cpu.get('threads','--')} threads"
            )


            load = data.get(
                "resources",
                {}
            ).get(
                "load_average",
                [0]
            )[0]


            self.load_label.setText(
                f"Load: {load}"
            )



            # uptime

            self.uptime_card.set_value(
                self.format_uptime(
                    data.get(
                        "uptime",
                        0
                    )
                )
            )


        except Exception as exc:


            self.status_label.setText(
                f"Dashboard error: {exc}"
            )



    def update_pool(
        self,
        data
    ):

        # Pool is currently taken
        # from summary.connection because
        # XMRig /pools returns 404.

        pass



    def update_cpu(
        self,
        data
    ):

        try:

            self.cpu_label.setText(
                f"CPU: {data}"
            )

        except Exception:

            pass
