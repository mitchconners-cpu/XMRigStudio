"""
ui/pool.py

XMRigStudio Production Pool Monitor v3.

Displays:
- Active pool
- Wallet
- Worker
- TLS
- Algorithm
- Difficulty
- Ping
- Accepted shares
- Rejected shares
- Connection status

Architecture:
- Uses BasePage foundation
- Receives MinerUpdater.pool_updated
- Uses cached updater state on startup
- Responsive layout
- Prevents horizontal overflow

Date:
7-17-2026
"""


from __future__ import annotations


import json

from pathlib import Path


from PySide6.QtWidgets import (
    QLabel,
    QGroupBox,
    QFormLayout,
    QSizePolicy,
)


from core.config import AppConfig

from ui.base_page import BasePage



class PoolPage(BasePage):


    def __init__(
        self,
        updater=None,
        parent=None
    ):

        super().__init__(
            "Pool Information",
            parent
        )


        self.updater = updater

        self.config = AppConfig()


        self.setup_ui()


        self.load_config_pool()


        self.connect_signals()



    # =====================================================
    # UI
    # =====================================================


    def setup_ui(self):


        self.pool_box = QGroupBox(
            "Current Mining Pool"
        )


        self.pool_box.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Fixed

        )


        form = QFormLayout()


        form.setFieldGrowthPolicy(
            QFormLayout.AllNonFixedFieldsGrow
        )



        self.pool_label = QLabel("-")

        self.wallet_label = QLabel("-")

        self.worker_label = QLabel("-")

        self.tls_label = QLabel("-")

        self.algo_label = QLabel("-")

        self.diff_label = QLabel("-")

        self.ping_label = QLabel("-")

        self.accepted_label = QLabel("0")

        self.rejected_label = QLabel("0")

        self.status_label = QLabel(
            "Waiting for miner..."
        )



        labels = [

            ("Pool:", self.pool_label),

            ("Wallet:", self.wallet_label),

            ("Worker:", self.worker_label),

            ("TLS:", self.tls_label),

            ("Algorithm:", self.algo_label),

            ("Difficulty:", self.diff_label),

            ("Ping:", self.ping_label),

            ("Accepted:", self.accepted_label),

            ("Rejected:", self.rejected_label),

            ("Status:", self.status_label),

        ]



        for name, widget in labels:

            widget.setWordWrap(True)

            widget.setSizePolicy(

                QSizePolicy.Expanding,

                QSizePolicy.Fixed

            )


            form.addRow(
                name,
                widget
            )



        self.pool_box.setLayout(
            form
        )



        self.add_widget(
            self.pool_box
        )


        self.add_stretch()



    # =====================================================
    # Signals
    # =====================================================


    def connect_signals(self):


        if not self.updater:

            return



        self.updater.pool_updated.connect(
            self.update_pool
        )



        #
        # Populate immediately if updater already
        # has a cached state
        #

        try:


            state = self.updater.get_state()


            pool = state.get(
                "pool",
                {}
            )


            if pool:

                self.update_pool(
                    pool
                )


        except Exception:

            pass



    # =====================================================
    # Config fallback
    # =====================================================


    def load_config_pool(self):


        try:


            path = Path(
                self.config.miner_config_path()
            )


            if not path.exists():

                return



            with open(

                path,

                "r",

                encoding="utf-8"

            ) as file:


                data = json.load(
                    file
                )



            pools = data.get(
                "pools",
                []
            )


            if not pools:

                return



            pool = pools[0]



            self.pool_label.setText(

                str(
                    pool.get(
                        "url",
                        "-"
                    )
                )

            )


            self.wallet_label.setText(

                str(
                    pool.get(
                        "user",
                        "-"
                    )
                )

            )


            self.worker_label.setText(

                str(
                    pool.get(
                        "rig-id",
                        "-"
                    )
                )

            )


            self.tls_label.setText(

                str(
                    pool.get(
                        "tls",
                        False
                    )
                )

            )


        except Exception as exc:


            self.status_label.setText(
                f"Config error: {exc}"
            )



    # =====================================================
    # Live Update
    # =====================================================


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



        self.wallet_label.setText(

            str(
                data.get(
                    "wallet",
                    self.wallet_label.text()
                )
            )

        )



        self.worker_label.setText(

            str(
                data.get(
                    "worker",
                    self.worker_label.text()
                )
            )

        )



        self.tls_label.setText(

            str(
                data.get(
                    "tls",
                    False
                )
            )

        )



        self.algo_label.setText(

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
                    0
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



        self.status_label.setText(
            "Connected to miner"
        )
