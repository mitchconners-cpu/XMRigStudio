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

Date: 7-15-2026
"""

from __future__ import annotations


import time
import traceback
import json

from pathlib import Path
from datetime import datetime


from PySide6.QtCore import (
    QThread,
    Signal
)


from core.api import MinerAPI
from core.config import AppConfig



class MinerUpdater(QThread):


    """
    Background miner data updater.
    """



    # =====================================================
    # Signals
    # =====================================================


    summary_updated = Signal(dict)

    cpu_updated = Signal(object)

    pool_updated = Signal(dict)

    status_updated = Signal(str)

    logs_updated = Signal(list)

    config_updated = Signal(dict)



    # =====================================================
    # Init
    # =====================================================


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


        self.config = AppConfig()


        self.interval = interval / 1000


        self.running = False


        self.logs = []


        self.last_summary = {}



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

        if not self.isRunning():

            self.running = True

            self.start()



    def stop(self):

        self.running = False


        self.add_log(
            "Updater stopped"
        )


        if self.isRunning():

            self.wait()



    # =====================================================
    # API Updates
    # =====================================================


    def update_summary(self):

        try:

            data = self.api.summary()


            if isinstance(
                data,
                dict
            ):

                self.last_summary = data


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
                f"CPU update error: {exc}"
            )



    # =====================================================
    # Pool Update
    # =====================================================


    def update_pool(self):

        try:


            pool_data = {}



            # ---------------------------------
            # First try live XMRig API
            # ---------------------------------

            connection = (

                self.last_summary

                .get(
                    "connection",
                    {}
                )

            )



            if isinstance(
                connection,
                dict
            ):

                pool_data.update(
                    connection
                )



            # ---------------------------------
            # Fallback to config.json
            # ---------------------------------

            if not pool_data:


                config_path = Path(

                    self.config.miner_config_path()

                )



                if config_path.exists():


                    with open(

                        config_path,

                        "r",

                        encoding="utf-8"

                    ) as file:


                        config=json.load(
                            file
                        )



                    pools = config.get(
                        "pools",
                        []
                    )



                    if pools:


                        pool = pools[0]



                        pool_url = pool.get(
                            "url",
                            "-"
                        )



                        pool_data = {


                            "pool":

                                pool_url,


                            "wallet":

                                pool.get(
                                    "user",
                                    "-"
                                ),


                            "worker":

                                pool.get(
                                    "rig-id",
                                    "-"
                                ),


                            "tls":

                                pool.get(
                                    "tls",
                                    False
                                ),


                            "algo":

                                "rx/0",


                            "diff":

                                "-",


                            "ping":

                                0,


                            "accepted":

                                0,


                            "rejected":

                                0,


                            "status":

                                "Loaded from config"


                        }



            self.pool_updated.emit(

                pool_data

            )



        except Exception as exc:


            self.add_log(

                f"Pool update error: {exc}"

            )



    # =====================================================
    # Config Update
    # =====================================================


    def update_config(self):

        try:

            data = self.api.config()


            if isinstance(
                data,
                dict
            ):


                self.config_updated.emit(
                    data
                )


        except Exception as exc:


            self.add_log(
                f"Config error: {exc}"
            )



    # =====================================================
    # Status
    # =====================================================


    def update_status(self):

        try:


            connection = (

                self.last_summary

                .get(
                    "connection",
                    {}
                )

            )



            if connection:


                self.status_updated.emit(

                    "Mining Connected"

                )


            else:


                self.status_updated.emit(

                    "Using Config / Waiting for Miner"

                )



        except Exception as exc:


            self.status_updated.emit(

                f"Status error: {exc}"

            )



    # =====================================================
    # Logs
    # =====================================================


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



                self.add_log(

                    "Miner data refreshed"

                )



            except Exception:


                traceback.print_exc()



            time.sleep(

                self.interval

            )
