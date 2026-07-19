"""
ui/config_page.py

XMRigStudio Production Configuration Viewer.

Displays:
- Current config.json path
- Pool settings
- Wallet
- Worker
- CPU settings
- API settings

Date added: 7-15-2026
"""

from __future__ import annotations


import json


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTextEdit,
    QPushButton,
    QMessageBox
)


from PySide6.QtCore import Qt


from core.config import AppConfig



class ConfigPage(QWidget):


    def __init__(
        self,
        updater,
        parent=None
    ):

        super().__init__(parent)


        self.updater = updater


        self.config = AppConfig()


        self.setup_ui()

        self.connect_signals()

        self.load_config()



    # =========================================
    # UI
    # =========================================


    def setup_ui(self):


        layout = QVBoxLayout(
            self
        )


        layout.setContentsMargins(
            12,
            12,
            12,
            12
        )


        layout.setSpacing(
            10
        )



        title = QLabel(
            "XMRig Configuration"
        )


        title.setAlignment(
            Qt.AlignCenter
        )


        title.setObjectName(
            "pageTitle"
        )


        layout.addWidget(
            title
        )



        self.path_label = QLabel(
            "Config: --"
        )


        self.path_label.setWordWrap(
            True
        )


        layout.addWidget(
            self.path_label
        )



        self.viewer = QTextEdit()


        self.viewer.setReadOnly(
            True
        )


        self.viewer.setLineWrapMode(
            QTextEdit.NoWrap
        )


        self.viewer.setMinimumHeight(
            450
        )


        layout.addWidget(
            self.viewer,
            1
        )



        self.refresh_button = QPushButton(
            "Refresh Config"
        )


        self.refresh_button.setFixedWidth(
            170
        )


        self.refresh_button.setFixedHeight(
            36
        )


        self.refresh_button.clicked.connect(
            self.load_config
        )



        button_row = QHBoxLayout()


        button_row.addStretch()


        button_row.addWidget(
            self.refresh_button
        )


        button_row.addStretch()



        layout.addLayout(
            button_row
        )



    # =========================================
    # Signals
    # =========================================


    def connect_signals(self):


        if hasattr(
            self.updater,
            "config_updated"
        ):


            self.updater.config_updated.connect(
                self.update_config
            )



    # =========================================
    # Load
    # =========================================


    def load_config(self):


        try:


            path = self.config.miner_config_path()



            self.path_label.setText(

                "Config: "
                +
                path

            )



            with open(

                path,

                "r",

                encoding="utf-8"

            ) as file:


                data = json.load(
                    file
                )



            self.display_config(
                data
            )



        except Exception as exc:


            self.viewer.setText(

                "Unable to load config:\n\n"
                +
                str(exc)

            )



    # =========================================
    # Update
    # =========================================


    def update_config(
        self,
        data
    ):


        if isinstance(
            data,
            dict
        ):

            self.display_config(
                data
            )



    # =========================================
    # Display
    # =========================================


    def display_config(
        self,
        data
    ):


        try:


            formatted = json.dumps(

                data,

                indent=4

            )


            self.viewer.setText(
                formatted
            )



        except Exception as exc:


            QMessageBox.warning(

                self,

                "Config Error",

                str(exc)

            )
