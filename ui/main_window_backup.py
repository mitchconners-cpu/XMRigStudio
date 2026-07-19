"""
ui/main_window.py

XMRigStudio Production Main Window.
"""

from __future__ import annotations

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QTabWidget,
    QSizePolicy,
)

from PySide6.QtCore import Qt

from core.miner_control import MinerControl

from ui.dashboard import Dashboard
from ui.cpu import CPUPage
from ui.pool import PoolPage
from ui.pool_setup import PoolSetupPage
from ui.config_page import ConfigPage
from ui.logs import LogsPage


class MainWindow(QMainWindow):

    def __init__(self, updater, parent=None):

        super().__init__(parent)

        self.updater = updater
        self.miner = MinerControl()

        self.setup_window()
        self.setup_ui()

    # -------------------------------------------------

    def setup_window(self):

        self.setWindowTitle("XMRigStudio")
        self.resize(1400, 850)

    # -------------------------------------------------

    def setup_ui(self):

        central = QWidget(self)
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)

        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        title = QLabel("XMRigStudio Mining Manager")
        title.setAlignment(Qt.AlignCenter)
        title.setObjectName("title")
        title.setFixedHeight(36)

        layout.addWidget(title)

        self.tabs = QTabWidget()

        self.tabs.setDocumentMode(False)
        self.tabs.setMovable(False)
        self.tabs.setUsesScrollButtons(True)
        self.tabs.setTabBarAutoHide(False)

        self.tabs.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding,
        )

        self.tabs.tabBar().setVisible(True)
        self.tabs.tabBar().setFixedHeight(40)

        layout.addWidget(self.tabs, 1)

        self.create_pages()

    # -------------------------------------------------

    def add_page(self, widget, title):

        widget.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding,
        )

        self.tabs.addTab(widget, title)

    # -------------------------------------------------

    def create_pages(self):

        pages = [

            (
                Dashboard(
                    updater=self.updater,
                    miner=self.miner,
                ),
                "Dashboard",
            ),

            (
                CPUPage(
                    self.updater,
                ),
                "CPU",
            ),

            (
                PoolPage(
                    self.updater,
                ),
                "Pool",
            ),

            (
                PoolSetupPage(
                    updater=self.updater,
                    miner=self.miner,
                ),
                "Pool Setup",
            ),

            (
                ConfigPage(
                    self.updater,
                ),
                "Config",
            ),

            (
                LogsPage(
                    self.updater,
                ),
                "Logs",
            ),

        ]

        for page, title in pages:

            self.add_page(page, title)

        print("Loaded tabs:", self.tabs.count())

    # -------------------------------------------------

    def showEvent(self, event):

        super().showEvent(event)

        self.tabs.tabBar().show()
        self.tabs.tabBar().raise_()

    # -------------------------------------------------

    def closeEvent(self, event):

        try:
            self.miner.stop()
        except Exception:
            pass

        try:
            self.updater.stop()
        except Exception:
            pass

        event.accept()
