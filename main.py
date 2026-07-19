"""
main.py

XMRigStudio Production Application Entry Point.

Handles:
- GUI startup
- Resource paths
- Logging
- Exception handling
- Authenticated Miner API
- Background updater
- Mining event monitor
- SQLite persistence
- Clean shutdown

Date:
7-16-2026

Production changes:
- Single MinerAPI instance
- Automatic XMRig API token loading
- Centralized XMRig paths
- Improved startup diagnostics
- Safer service shutdown
"""


from __future__ import annotations


import sys
import os
import traceback
import logging


from pathlib import Path


from PySide6.QtWidgets import QApplication


from core.api import MinerAPI
from core.updater import MinerUpdater
from core.database import Database
from core.event_monitor import MinerEventMonitor


from ui.main_window import MainWindow
from ui.styles import APP_STYLE



APP_NAME = "XMRigStudio"



# =====================================================
# XMRig Paths
# =====================================================


XMRIG_DIR = Path(
    "/Users/alexandercarl/xmrig"
)


XMRIG_CONFIG = (
    XMRIG_DIR
    /
    "config.json"
)


XMRIG_LOG = (
    XMRIG_DIR
    /
    "xmrig.log"
)



# =====================================================
# Resource Paths
# =====================================================


def resource_path(relative):

    if getattr(
        sys,
        "frozen",
        False
    ):

        base = Path(
            sys._MEIPASS
        )

    else:

        base = Path(
            __file__
        ).parent


    return base / relative



# =====================================================
# Application Data Path
# =====================================================


def app_data_path():


    if sys.platform == "darwin":

        path = (

            Path.home()

            /
            "Library"

            /
            "Application Support"

            /
            APP_NAME

        )


    elif sys.platform == "win32":

        path = (

            Path(
                os.getenv(
                    "APPDATA"
                )
            )

            /
            APP_NAME

        )


    else:

        path = (

            Path.home()

            /
            ".xmrigstudio"

        )


    path.mkdir(
        parents=True,
        exist_ok=True
    )


    return path



# =====================================================
# Logging
# =====================================================


def setup_logging():


    log_dir = (

        app_data_path()

        /
        "logs"

    )


    log_dir.mkdir(
        exist_ok=True
    )


    logging.basicConfig(

        filename=str(
            log_dir
            /
            "xmrigstudio.log"
        ),

        level=logging.INFO,

        format=(
            "%(asctime)s "
            "%(levelname)s "
            "%(message)s"
        )

    )



# =====================================================
# Exception Handler
# =====================================================


def exception_hook(
    exc_type,
    exc_value,
    exc_traceback
):


    if issubclass(
        exc_type,
        KeyboardInterrupt
    ):

        sys.__excepthook__(
            exc_type,
            exc_value,
            exc_traceback
        )

        return



    error = "".join(

        traceback.format_exception(
            exc_type,
            exc_value,
            exc_traceback
        )

    )


    logging.error(
        error
    )


    print(
        error
    )



sys.excepthook = exception_hook



# =====================================================
# Main
# =====================================================


def main():


    setup_logging()


    logging.info(
        "Starting XMRigStudio"
    )



    app = QApplication(
        sys.argv
    )


    app.setApplicationName(
        APP_NAME
    )



    database = None

    updater = None

    event_monitor = None

    window = None



    # =================================================
    # Database
    # =================================================


    try:


        database = Database(

            app_data_path()
            /
            "data"
            /
            "xmrigstudio.db"

        )


        logging.info(
            "SQLite database initialized"
        )


    except Exception:


        logging.exception(
            "Database initialization failed"
        )



    # =================================================
    # Authenticated Miner API
    # =================================================


    try:


        api = MinerAPI(

            config_path=XMRIG_CONFIG

        )


        logging.info(
            "Miner API initialized"
        )


        logging.info(
            "API token loaded: %s",
            bool(
                api.token
            )
        )


        print(
            "XMRig API token loaded:",
            api.token
        )


    except Exception as exc:


        logging.exception(
            "Miner API initialization failed"
        )


        print(
            f"API error: {exc}"
        )


        return 1



    # =================================================
    # Miner Updater
    # =================================================


    try:


        updater = MinerUpdater(

            api=api,

            database=database,

            interval=5000

        )


        logging.info(
            "Miner updater created"
        )


    except Exception:


        logging.exception(
            "Updater creation failed"
        )


        return 1



    # =================================================
    # Event Monitor
    # =================================================


    try:


        event_monitor = MinerEventMonitor(

            logfile=XMRIG_LOG,

            database=database

        )


        event_monitor.start()


        logging.info(
            "Mining event monitor started"
        )


    except Exception:


        logging.exception(
            "Event monitor startup failed"
        )



    # =================================================
    # Main Window
    # =================================================


    try:


        window = MainWindow(

            updater=updater,

            event_monitor=event_monitor,

            database=database

        )


        window.show()


        print(
            "MAIN WINDOW SHOWN"
        )


    except Exception:


        logging.exception(
            "Main window creation failed"
        )


        return 1



    # =================================================
    # Styles
    # =================================================


    try:


        app.setStyleSheet(
            APP_STYLE
        )


        logging.info(
            "Stylesheet applied"
        )


    except Exception:


        logging.exception(
            "Stylesheet failed"
        )



    # =================================================
    # Tabs
    # =================================================


    try:


        window.force_tab_visibility()


    except Exception:


        logging.exception(
            "Tab visibility repair failed"
        )



    # =================================================
    # Start updater
    # =================================================


    updater.start_updater()



    # =================================================
    # Qt Loop
    # =================================================


    try:


        exit_code = app.exec()


    finally:


        logging.info(
            "Stopping services"
        )



        try:

            if updater:

                updater.stop()


        except Exception:


            logging.exception(
                "Updater shutdown failed"
            )



        try:

            if event_monitor:

                event_monitor.stop()


        except Exception:


            logging.exception(
                "Event monitor shutdown failed"
            )



        try:

            if database:

                database.close()


                logging.info(
                    "Database closed"
                )


        except Exception:


            logging.exception(
                "Database close failed"
            )



    logging.info(
        "XMRigStudio closed"
    )


    return exit_code



if __name__ == "__main__":

    sys.exit(
        main()
    )
