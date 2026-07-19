"""
core/miner_updater.py

XMRigStudio Live Miner Data Updater.
"""


from __future__ import annotations

import time

from PySide6.QtCore import (
    QThread,
    Signal
)



class MinerUpdater(QThread):


    stats_updated = Signal(dict)


    def __init__(
        self,
        api,
        interval=5000,
        parent=None
    ):

        super().__init__(parent)

        self.api = api

        self.interval = interval / 1000

        self.running = True



    def run(self):

        while self.running:


            data = {


                "summary":
                    self.api.summary(),


                "backend":
                    self.api.backends(),


                "connection":
                    self.api.connection()

            }



            self.stats_updated.emit(
                data
            )


            time.sleep(
                self.interval
            )



    def stop(self):

        self.running = False

        self.wait()
