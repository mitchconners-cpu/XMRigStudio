"""
ui/main_window.py

XMRigStudio Production Main Window v6.

Fixes:
- Prevents QThread destruction while running
- Keeps updater reference alive
- Keeps event monitor reference alive
- Proper shutdown ordering
- Responsive window sizing
- Prevents page overflow
- Stable tab sizing
- Centralized page creation

Date:
7-17-2026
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

from PySide6.QtCore import (
    Qt,
    QTimer,
)


from core.miner_control import MinerControl


from ui.dashboard import Dashboard
from ui.cpu import CPUPage
from ui.pool import PoolPage
from ui.pool_setup import PoolSetupPage
from ui.config_page import ConfigPage
from ui.logs import LogsPage
from ui.events_page import EventsPage



class MainWindow(QMainWindow):


    def __init__(
        self,
        updater,
        event_monitor=None,
        database=None,
        parent=None
    ):

        super().__init__(parent)


        #
        # IMPORTANT:
        # Keep strong references.
        # Prevents:
        # QThread: Destroyed while thread is still running
        #

        self.updater = updater

        self.event_monitor = event_monitor

        self.database = database


        self.miner = MinerControl()


        self.setup_window()

        self.setup_ui()

        self.connect_events()


        QTimer.singleShot(
            500,
            self.initial_refresh
        )



    # =====================================================
    # Window
    # =====================================================

    def setup_window(self):


        self.setWindowTitle(
            "XMRigStudio"
        )


        #
        # Better default dimensions
        # Fits normal 1080p displays
        #

        self.resize(
            1200,
            750
        )


        self.setMinimumSize(
            900,
            600
        )



    # =====================================================
    # Initial Refresh
    # =====================================================

    def initial_refresh(self):


        try:


            if not self.updater:

                return



            self.updater.update_summary()

            self.updater.update_cpu()

            self.updater.update_pool()

            self.updater.update_config()

            self.updater.update_status()



        except Exception as exc:


            print(
                "Initial refresh failed:",
                exc
            )



    # =====================================================
    # Events
    # =====================================================

    def connect_events(self):


        if self.event_monitor:


            self.event_monitor.event_received.connect(
                self.events_page.add_event
            )



    # =====================================================
    # UI
    # =====================================================

    def setup_ui(self):


        central = QWidget(
            self
        )


        self.setCentralWidget(
            central
        )


        layout = QVBoxLayout(
            central
        )


        layout.setContentsMargins(
            8,
            8,
            8,
            8
        )


        layout.setSpacing(
            8
        )



        title = QLabel(
            "XMRigStudio Mining Manager"
        )


        title.setObjectName(
            "title"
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



        self.tabs = QTabWidget()


        self.tabs.setUsesScrollButtons(
            True
        )


        self.tabs.setElideMode(
            Qt.ElideRight
        )


        self.tabs.tabBar().setExpanding(
            False
        )


        self.tabs.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )


        layout.addWidget(
            self.tabs,
            1
        )


        self.create_pages()



    # =====================================================
    # Pages
    # =====================================================

    def add_page(
        self,
        widget,
        name
    ):


        widget.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )


        self.tabs.addTab(
            widget,
            name
        )



    def create_pages(self):


        self.dashboard = Dashboard(
            updater=self.updater,
            miner=self.miner
        )


        self.cpu_page = CPUPage(
            self.updater
        )


        self.pool_page = PoolPage(
            self.updater
        )


        self.pool_setup_page = PoolSetupPage(
            updater=self.updater,
            miner=self.miner
        )


        self.config_page = ConfigPage(
            self.updater
        )


        self.logs_page = LogsPage(
            self.updater
        )


        self.events_page = EventsPage(
            database=self.database
        )


        pages = [

            (
                self.dashboard,
                "Dashboard"
            ),

            (
                self.cpu_page,
                "CPU"
            ),

            (
                self.pool_page,
                "Pool"
            ),

            (
                self.pool_setup_page,
                "Pool Setup"
            ),

            (
                self.config_page,
                "Config"
            ),

            (
                self.logs_page,
                "Logs"
            ),

            (
                self.events_page,
                "Mining Events"
            )

        ]



        for page, name in pages:

            self.add_page(
                page,
                name
            )



    # =====================================================
    # Display
    # =====================================================

    def showEvent(
        self,
        event
    ):

        super().showEvent(
            event
        )


        self.tabs.tabBar().show()

        self.tabs.tabBar().raise_()



    # =====================================================
    # Shutdown
    # =====================================================

    def closeEvent(
        self,
        event
    ):


        #
        # Stop updater FIRST.
        # Prevents Qt destroying running QThread.
        #

        try:

            if self.updater:

                self.updater.stop()


        except Exception as exc:

            print(
                "Updater shutdown error:",
                exc
            )



        try:

            if self.event_monitor:

                self.event_monitor.stop()


        except Exception:

            pass



        try:

            self.miner.stop()


        except Exception:

            pass



        event.accept()
