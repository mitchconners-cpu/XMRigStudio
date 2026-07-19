"""
ui/logs.py

XMRigStudio Production Log Viewer.

Displays:
- XMRig console output
- Pool events
- Accepted shares
- Rejected shares
- Connection status
- API activity

Sources:
- MinerUpdater logs_updated signal
- XMRig log file

Production update:
7-16-2026

Fixes:
- Incorrect log path
- Qt list conversion errors
- Missing QMessageBox import
- Better updater compatibility
"""

from __future__ import annotations


from pathlib import Path


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTextEdit,
    QPushButton,
    QHBoxLayout,
    QMessageBox,
)


from PySide6.QtCore import Qt


from core.config import AppConfig



class LogsPage(QWidget):


    def __init__(
        self,
        updater=None,
        parent=None
    ):

        super().__init__(parent)


        self.updater = updater


        self.config = AppConfig()



        # IMPORTANT:
        # Matches your LaunchDaemon:
        #
        # /Users/alexandercarl/xmrig/xmrig.log
        #

        self.log_file = Path(
            "/Users/alexandercarl/xmrig/xmrig.log"
        )



        self.setup_ui()


        self.connect_signals()


        self.load_logs()



    # =====================================================
    # UI
    # =====================================================


    def setup_ui(self):


        layout = QVBoxLayout(
            self
        )


        layout.setSpacing(
            10
        )



        title = QLabel(
            "Miner Logs"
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



        self.path_label = QLabel()


        self.path_label.setText(

            f"Log: {self.log_file}"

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


        layout.addWidget(
            self.viewer,
            1
        )



        buttons = QHBoxLayout()



        self.refresh = QPushButton(
            "Refresh"
        )


        self.clear = QPushButton(
            "Clear View"
        )



        buttons.addStretch()


        buttons.addWidget(
            self.refresh
        )


        buttons.addWidget(
            self.clear
        )


        buttons.addStretch()



        layout.addLayout(
            buttons
        )



        self.refresh.clicked.connect(
            self.load_logs
        )


        self.clear.clicked.connect(
            self.viewer.clear
        )



    # =====================================================
    # Signals
    # =====================================================


    def connect_signals(self):


        if not self.updater:

            return



        if hasattr(
            self.updater,
            "logs_updated"
        ):


            self.updater.logs_updated.connect(
                self.update_logs
            )



    # =====================================================
    # File Loader
    # =====================================================


    def load_logs(self):


        try:


            if not self.log_file.exists():


                self.viewer.setText(

                    "No xmrig.log found\n\n"

                    f"Expected:\n{self.log_file}"

                )


                return



            with open(

                self.log_file,

                "r",

                encoding="utf-8",

                errors="ignore"

            ) as file:


                data = file.read()



            self.viewer.setPlainText(
                data
            )


            self.scroll_bottom()



        except Exception as exc:


            self.viewer.setText(

                f"Log read error:\n\n{exc}"

            )



    # =====================================================
    # Live Updates
    # =====================================================


    def update_logs(
        self,
        data
    ):


        try:


            if isinstance(
                data,
                str
            ):


                self.viewer.append(
                    data
                )



            elif isinstance(
                data,
                list
            ):


                for item in data:

                    self.viewer.append(
                        str(item)
                    )



            elif isinstance(
                data,
                dict
            ):


                message = data.get(
                    "message",
                    str(data)
                )


                self.viewer.append(
                    str(message)
                )



            self.scroll_bottom()



        except Exception as exc:


            print(
                "Log update error:",
                exc
            )



    # =====================================================
    # Helpers
    # =====================================================


    def scroll_bottom(self):


        scrollbar = (
            self.viewer.verticalScrollBar()
        )


        scrollbar.setValue(
            scrollbar.maximum()
        )
