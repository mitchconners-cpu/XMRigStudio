"""
core/updater.py

XMRigStudio Production Miner Updater.

Background QThread responsible for:
- Miner summary updates
- CPU backend updates
- Pool updates
- Config updates
- Status updates
- Log updates

Feeds PySide6 GUI widgets.

[Date added: 7-15-2026]
[chglog]:
"""

from __future__ import annotations


import time
import traceback
from datetime import datetime


from PySide6.QtCore import (
    QThread,
    Signal
)


from core.api import MinerAPI



class MinerUpdater(QThread):
    """
    Background updater thread.

    Polls XMRig API and emits
    GUI update signals.
    """


    # GUI signals

    summary_updated = Signal(dict)

    cpu_updated = Signal(dict)

    pool_updated = Signal(dict)

    status_updated = Signal(str)

    logs_updated = Signal(list)

    config_updated = Signal(dict)



    def __init__(
        self,
        api=None,
        parent=None,
        interval=2000
    ):

        super().__init__(parent)


        self.api = (
            api
            if api is not None
            else MinerAPI()
        )


        self.interval = (
            interval / 1000
        )


        self.running = True


        self.logs = []



    # =====================================================
    # Logging
    # =====================================================


    def add_log(
        self,
        message
    ):

        timestamp = datetime.now().strftime(
            "%H:%M:%S"
        )


        entry = (
            f"[{timestamp}] {message}"
        )


        self.logs.append(
            entry
        )


        if len(self.logs) > 500:

            self.logs.pop(0)



    # =====================================================
    # Start / Stop
    # =====================================================


    def start_updater(self):

        """
        Compatibility wrapper used by main.py.
        """

        if not self.isRunning():

            self.running = True

            self.start()



    def stop(self):

        self.running = False


        self.add_log(
            "Updater stopped"
        )


        self.wait()



    # =====================================================
    # API Updates
    # =====================================================


    def update_summary(self):

        try:

            data = self.api.summary()


            self.summary_updated.emit(
                data
            )


        except Exception as exc:

            self.add_log(
                f"Summary error: {exc}"
            )



    def update_cpu(self):

        try:

            data = self.api.backends()


            self.cpu_updated.emit(
                data
            )


        except Exception as exc:

            self.add_log(
                f"CPU error: {exc}"
            )



    def update_pool(self):

        try:

            data = self.api.pools()


            self.pool_updated.emit(
                data
            )


        except Exception as exc:

            self.add_log(
                f"Pool error: {exc}"
            )



    def update_config(self):

        try:

            data = self.api.config()


            self.config_updated.emit(
                data
            )


        except Exception as exc:

            self.add_log(
                f"Config error: {exc}"
            )



    def update_status(self):

        try:

            self.status_updated.emit(
                "Miner connected"
            )


        except Exception as exc:

            self.status_updated.emit(
                f"Status error: {exc}"
            )



    def update_logs(self):

        try:

            self.logs_updated.emit(
                self.logs.copy()
            )


        except Exception:

            traceback.print_exc()



    # =====================================================
    # Thread Loop
    # =====================================================


    def run(self):

        self.add_log(
            "Miner updater started"
        )


        while self.running:


            try:

                self.update_summary()

                self.update_cpu()

                self.update_pool()

                self.update_config()

                self.update_status()

                self.update_logs()


            except Exception:

                traceback.print_exc()


            time.sleep(
                self.interval
            )
