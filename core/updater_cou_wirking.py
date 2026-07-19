"""
core/updater.py

XMRigStudio Production Miner Updater v5.

Responsibilities:
- Poll XMRig HTTP API
- Feed GUI pages
- Update CPU backend
- Update pool connection
- Update configuration
- Store hashrate history
- Maintain GUI logs

Production fixes:
- Guaranteed CPU signal payload
- Uses raw XMRig backend when available
- Pool data from summary connection
- Safe Qt signal types
- Safe database writes
- Handles list values from XMRig
- Handles API authentication failures
- Thread safe polling

Date: 7-16-2026
"""


from __future__ import annotations


import time
import traceback


from datetime import datetime


from PySide6.QtCore import (
    QThread,
    Signal,
)


from core.api import MinerAPI



class MinerUpdater(QThread):


    # =====================================================
    # Signals
    # =====================================================


    summary_updated = Signal(dict)

    cpu_updated = Signal(dict)

    pool_updated = Signal(dict)

    config_updated = Signal(dict)

    status_updated = Signal(dict)

    logs_updated = Signal(list)



    # =====================================================
    # Init
    # =====================================================


    def __init__(
        self,
        api=None,
        database=None,
        interval=5000,
        parent=None
    ):

        super().__init__(parent)


        self.api = (
            api
            if api
            else MinerAPI()
        )


        self.database = database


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


        entry = (

            f"[{datetime.now().strftime('%H:%M:%S')}] "
            f"{message}"

        )


        self.logs.append(
            entry
        )


        if len(self.logs) > 500:

            self.logs.pop(0)



    # =====================================================
    # Summary
    # =====================================================


    def update_summary(self):

        try:

            data = self.api.summary()


            if not isinstance(
                data,
                dict
            ):

                data = {}


            self.summary_updated.emit(
                data
            )


            self.save_hashrate(
                data
            )


        except Exception as exc:

            self.add_log(
                f"Summary error: {exc}"
            )



    # =====================================================
    # CPU
    # =====================================================


    def update_cpu(self):

        try:


            #
            # Get RAW XMRig backend data
            #

            raw = self.api.backends()



            cpu = None



            if isinstance(
                raw,
                list
            ):


                for backend in raw:


                    if (

                        isinstance(
                            backend,
                            dict
                        )

                        and

                        backend.get(
                            "type"
                        )
                        ==
                        "cpu"

                    ):

                        cpu = backend

                        break



            elif isinstance(
                raw,
                dict
            ):


                backends = raw.get(
                    "backends",
                    []
                )


                for backend in backends:


                    if (

                        isinstance(
                            backend,
                            dict
                        )

                        and

                        backend.get(
                            "type"
                        )
                        ==
                        "cpu"

                    ):

                        cpu = backend

                        break



            if not cpu:


                self.add_log(
                    "CPU backend unavailable"
                )


                return



            #
            # Normalize dangerous values
            #

            if isinstance(
                cpu.get("hashrate"),
                list
            ):

                cpu["hashrate"] = (

                    cpu["hashrate"][0]

                    if cpu["hashrate"]

                    else 0

                )



            if not isinstance(
                cpu.get("threads"),
                list
            ):

                cpu["threads"] = []



            #
            # Emit directly
            #

            self.cpu_updated.emit(
                dict(cpu)
            )



        except Exception as exc:


            self.add_log(
                f"CPU error: {exc}"
            )



    # =====================================================
    # Pool
    # =====================================================


    def update_pool(self):


        try:


            summary = self.api.summary()



            if not isinstance(
                summary,
                dict
            ):

                return



            connection = summary.get(
                "connection",
                {}
            )



            if not isinstance(
                connection,
                dict
            ):

                return



            pool = {


                "pool":
                    str(
                        connection.get(
                            "pool",
                            "-"
                        )
                    ),


                "ping":
                    int(
                        connection.get(
                            "ping",
                            0
                        )
                    ),


                "diff":
                    int(
                        connection.get(
                            "diff",
                            0
                        )
                    ),


                "accepted":
                    int(
                        connection.get(
                            "accepted",
                            0
                        )
                    ),


                "rejected":
                    int(
                        connection.get(
                            "rejected",
                            0
                        )
                    ),


                "algo":
                    str(
                        connection.get(
                            "algo",
                            "-"
                        )
                    ),


                "tls":
                    bool(
                        connection.get(
                            "tls"
                        )
                    )

            }



            self.pool_updated.emit(
                pool
            )



        except Exception as exc:


            self.add_log(
                f"Pool error: {exc}"
            )



    # =====================================================
    # Config
    # =====================================================


    def update_config(self):

        try:

            data = self.api.config()


            if not isinstance(
                data,
                dict
            ):

                data = {}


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

            online = self.api.is_online()



            self.status_updated.emit(

                {

                    "online":
                        bool(online),

                    "message":
                        (
                            "Miner connected"
                            if online
                            else
                            "Miner offline"
                        )

                }

            )


        except Exception as exc:


            self.status_updated.emit(

                {

                    "online":
                        False,

                    "message":
                        str(exc)

                }

            )



    # =====================================================
    # Database
    # =====================================================


    def save_hashrate(
        self,
        summary
    ):


        if not self.database:

            return



        try:


            hr = summary.get(
                "hashrate",
                {}
            )


            value = 0



            if isinstance(
                hr,
                dict
            ):


                value = hr.get(
                    "total",
                    0
                )



                if isinstance(
                    value,
                    list
                ):

                    value = (
                        value[0]
                        if value
                        else 0
                    )



            results = summary.get(
                "results",
                {}
            )



            accepted = results.get(
                "shares_good",
                0
            )


            rejected = results.get(
                "shares_bad",
                0
            )



            self.database.add_hashrate(

                float(value),

                int(accepted),

                int(rejected)

            )


        except Exception as exc:


            self.add_log(
                f"Hashrate save error: {exc}"
            )



    # =====================================================
    # Logs
    # =====================================================


    def update_logs(self):


        self.logs_updated.emit(
            list(self.logs)
        )



    # =====================================================
    # Thread
    # =====================================================


    def start_updater(self):


        if not self.isRunning():

            self.running = True

            self.start()



    def stop(self):


        self.running = False

        self.wait()



    # =====================================================
    # Run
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


                self.add_log(
                    traceback.format_exc()
                )



            time.sleep(
                self.interval
            )
