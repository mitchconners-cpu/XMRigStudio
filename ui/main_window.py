"""
ui/main_window.py

XMRigStudio Production Main Window v7.

Features:
- Application menu bar
- Toolbar foundation
- File operations hooks
- Configuration menu hooks
- View menu hooks
- Help menu hooks
- Theme switching hooks
- Safe updater shutdown
- Responsive window sizing

Compatible with:
- MinerUpdater
- Database
- Dashboard
- CPUPage
- PoolPage
- PoolSetupPage
- ConfigPage
- LogsPage
- EventsPage

Date:
7-17-2026
"""


from __future__ import annotations


import json
from pathlib import Path


from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QLabel,
    QTabWidget,
    QSizePolicy,
    QFileDialog,
    QMessageBox,
    QToolBar,
)


from PySide6.QtGui import (
    QAction,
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
        # Keep references alive
        #

        self.updater = updater

        self.event_monitor = event_monitor

        self.database = database


        self.miner = MinerControl()


        self.current_theme = "dark"


        self.setup_window()

        self.setup_actions()

        self.setup_menus()

        self.setup_toolbar()

        self.setup_ui()

        self.connect_events()


        QTimer.singleShot(
            500,
            self.initial_refresh
        )



    # =====================================================
    # Window Setup
    # =====================================================

    def setup_window(self):


        self.setWindowTitle(
            "XMRigStudio"
        )


        self.resize(
            1200,
            750
        )


        self.setMinimumSize(
            900,
            600
        )



    # =====================================================
    # Actions
    # =====================================================

    def setup_actions(self):


        #
        # File
        #

        self.new_window_action = QAction(
            "New Window",
            self
        )


        self.save_action = QAction(
            "Save",
            self
        )


        self.save_as_action = QAction(
            "Save As",
            self
        )


        self.exit_action = QAction(
            "Exit",
            self
        )


        #
        # Config
        #

        self.new_config_action = QAction(
            "New Configuration",
            self
        )


        #
        # View
        #

        self.pool_list_action = QAction(
            "Pool List",
            self
        )


        self.history_action = QAction(
            "Accepted Shares History",
            self
        )


        self.dark_action = QAction(
            "Dark Mode",
            self
        )


        self.light_action = QAction(
            "Light Mode",
            self
        )


        #
        # Help
        #

        self.user_guide_action = QAction(
            "User Guide",
            self
        )


        self.about_action = QAction(
            "About XMRigStudio",
            self
        )


        #
        # Contact
        #

        self.contact_action = QAction(
            "Contact Alex",
            self
        )


        #
        # Maintenance
        #

        self.support_action = QAction(
            "Maintenance Support",
            self
        )



    # =====================================================
    # Menu Bar
    # =====================================================

    def setup_menus(self):


        menu = self.menuBar()



        #
        # File
        #

        file_menu = menu.addMenu(
            "File"
        )


        file_menu.addAction(
            self.new_window_action
        )


        file_menu.addSeparator()


        file_menu.addAction(
            self.save_action
        )


        file_menu.addAction(
            self.save_as_action
        )


        file_menu.addSeparator()


        file_menu.addAction(
            self.exit_action
        )



        #
        # Config
        #

        config_menu = menu.addMenu(
            "Config"
        )


        config_menu.addAction(
            self.new_config_action
        )



        #
        # View
        #

        view_menu = menu.addMenu(
            "View"
        )


        view_menu.addAction(
            self.pool_list_action
        )


        view_menu.addAction(
            self.history_action
        )


        theme_menu = view_menu.addMenu(
            "Theme"
        )


        theme_menu.addAction(
            self.dark_action
        )


        theme_menu.addAction(
            self.light_action
        )



        #
        # Tools
        #

        tools_menu = menu.addMenu(
            "Tools"
        )


        tools_menu.addAction(
            self.support_action
        )



        #
        # Help
        #

        help_menu = menu.addMenu(
            "Help"
        )


        help_menu.addAction(
            self.user_guide_action
        )


        help_menu.addAction(
            self.about_action
        )



        #
        # Contact
        #

        contact_menu = menu.addMenu(
            "Contact"
        )


        contact_menu.addAction(
            self.contact_action
        )



        #
        # Connections
        #

        self.exit_action.triggered.connect(
            self.close
        )


        self.save_action.triggered.connect(
            self.save_data
        )


        self.save_as_action.triggered.connect(
            self.save_as
        )

    # =====================================================
    # Toolbar
    # =====================================================

    def setup_toolbar(self):


        toolbar = QToolBar(
            "XMRigStudio Tools",
            self
        )


        toolbar.setMovable(
            False
        )


        toolbar.setFloatable(
            False
        )


        self.addToolBar(
            toolbar
        )


        toolbar.addAction(
            self.save_action
        )


        toolbar.addSeparator()


        toolbar.addAction(
            self.new_config_action
        )


        toolbar.addSeparator()


        toolbar.addAction(
            self.about_action
        )



    # =====================================================
    # Main UI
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
            10,
            10,
            10,
            10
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


        self.tabs.setDocumentMode(
            True
        )


        self.tabs.setUsesScrollButtons(
            True
        )


        self.tabs.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )


        layout.addWidget(
            self.tabs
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
    # Saving
    # =====================================================

    def save_data(self):


        try:


            path, _ = QFileDialog.getSaveFileName(

                self,

                "Save XMRigStudio Data",

                "xmrigstudio_export.json",

                "JSON Files (*.json)"

            )


            if not path:

                return



            data = {


                "logs":

                    getattr(
                        self.logs_page,
                        "logs",
                        []
                    ),


                "timestamp":

                    str(
                        __import__(
                            "datetime"
                        ).datetime.now()
                    )

            }



            with open(

                path,

                "w",

                encoding="utf-8"

            ) as file:


                json.dump(

                    data,

                    file,

                    indent=4

                )



        except Exception as exc:


            QMessageBox.warning(

                self,

                "Save Error",

                str(exc)

            )



    def save_as(self):


        self.save_data()



    # =====================================================
    # Future Menu Hooks
    # =====================================================

    def open_about(self):

        QMessageBox.information(

            self,

            "About XMRigStudio",

            "XMRigStudio Mining Manager\nVersion 7\nAuthor: Alex Carl"

        )



    def open_contact(self):


        QMessageBox.information(

            self,

            "Contact",

            "Contact Alex at alexcarll@yahoo.com"

        )



    def open_user_guide(self):


        QMessageBox.information(

            self,

            "User Guide",

            "Documentation will be available in the Help section."

        )



    def toggle_dark_mode(self):


        self.current_theme = "dark"



    def toggle_light_mode(self):


        self.current_theme = "light"



    # =====================================================
    # Shutdown
    # =====================================================

    def closeEvent(
        self,
        event
    ):


        try:


            if self.updater:


                self.updater.stop()



        except Exception:


            pass



        try:


            if self.event_monitor:


                self.event_monitor.stop()



        except Exception:


            pass



        try:


            self.miner.stop()



        except Exception:


            pass



        try:


            if self.database:


                self.database.close()



        except Exception:


            pass



        event.accept()
