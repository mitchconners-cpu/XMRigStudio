"""
core/updater.py

XMRigStudio Production Miner Updater v7.

Central Miner State Engine.

Responsibilities:
- Poll XMRig HTTP API
- Maintain synchronized miner state
- Feed GUI pages
- Update CPU backend
- Update pool connection
- Update configuration
- Store hashrate history
- Maintain GUI logs

Compatibility:
- MainWindow
- Dashboard
- CPUPage
- PoolPage
- PoolSetupPage
- ConfigPage
- LogsPage
- EventsPage

Production features:
- Single refresh snapshot
- Cached state model
- Legacy method compatibility
- Safe Qt signals
- Safe database writes
- XMRig list normalization
- Thread-safe polling

Date:
7-17-2026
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


        self.state = {

            "summary": {},

            "cpu": {},

            "pool": {},

            "config": {},

            "status": {}

        }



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
    # Helpers
    # =====================================================


    def safe_value(
        self,
        value,
        default=0
    ):

        if isinstance(
            value,
            list
        ):

            return (
                value[0]
                if value
                else default
            )


        return value



    # =====================================================
    # Compatibility API
    # =====================================================


    def update_summary(self):

        self.refresh_state()



    def update_pool(self):

        if not self.state["summary"]:

            self.refresh_state()

        else:

            self.update_pool_from_state()



    def get_state(self):

        return dict(
            self.state
        )



    # =====================================================
    # Full Refresh
    # =====================================================


    def refresh_state(self):

        try:


            summary = self.api.summary()



            if not isinstance(
                summary,
                dict
            ):

                summary = {}



            self.state["summary"] = summary



            self.summary_updated.emit(
                dict(summary)
            )


            self.update_pool_from_state()


            self.save_hashrate()



        except Exception as exc:


            self.add_log(
                f"Summary error: {exc}"
            )



    # =====================================================
    # CPU
    # =====================================================


    def update_cpu(self):

        try:


            raw = self.api.backends()


            cpu = None



            backends = []


            if isinstance(
                raw,
                dict
            ):

                backends = raw.get(
                    "backends",
                    []
                )


            elif isinstance(
                raw,
                list
            ):

                backends = raw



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



            cpu["hashrate"] = self.safe_value(
                cpu.get(
                    "hashrate"
                ),
                0
            )


            if not isinstance(
                cpu.get(
                    "threads"
                ),
                list
            ):

                cpu["threads"] = []



            self.state["cpu"] = cpu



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


    def update_pool_from_state(self):

        try:


            summary = self.state.get(
                "summary",
                {}
            )


            connection = summary.get(
                "connection",
                {}
            )


            results = summary.get(
                "results",
                {}
            )


            if not isinstance(
                connection,
                dict
            ):

                connection = {}


            if not isinstance(
                results,
                dict
            ):

                results = {}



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
                        results.get(
                            "shares_good",
                            0
                        )
                    ),


                "rejected":
                    int(
                        results.get(
                            "shares_bad",
                            0
                        )
                    ),


                "algo":
                    str(
                        connection.get(
                            "algo",
                            summary.get(
                                "algo",
                                "-"
                            )
                        )
                    ),


                "tls":
                    bool(
                        connection.get(
                            "tls",
                            False
                        )
                    )

            }



            #
            # Add config identity
            #

            try:


                config = self.api.config()


                pools = config.get(
                    "pools",
                    []
                )


                if pools:


                    current = pools[0]


                    pool["wallet"] = (
                        current.get(
                            "user",
                            "-"
                        )
                    )


                    pool["worker"] = (
                        current.get(
                            "rig-id",
                            "-"
                        )
                    )


            except Exception:

                pass



            self.state["pool"] = pool



            self.pool_updated.emit(
                dict(pool)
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



            self.state["config"] = data



            self.config_updated.emit(
                dict(data)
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



            status = {

                "online":
                    bool(
                        online
                    ),

                "message":
                    (
                        "Miner connected"
                        if online
                        else
                        "Miner offline"
                    )

            }



            self.state["status"] = status



            self.status_updated.emit(
                status
            )



        except Exception as exc:


            self.status_updated.emit(

                {

                    "online": False,

                    "message": str(exc)

                }

            )



    # =====================================================
    # Database
    # =====================================================


    def save_hashrate(self):

        if not self.database:

            return


        try:


            summary = self.state["summary"]


            hr = summary.get(
                "hashrate",
                {}
            )


            value = 0


            if isinstance(
                hr,
                dict
            ):

                value = self.safe_value(
                    hr.get(
                        "total",
                        0
                    )
                )



            results = summary.get(
                "results",
                {}
            )


            self.database.add_hashrate(

                float(value),

                int(
                    results.get(
                        "shares_good",
                        0
                    )
                ),

                int(
                    results.get(
                        "shares_bad",
                        0
                    )
                )

            )



        except Exception as exc:


            self.add_log(
                f"Database error: {exc}"
            )



    # =====================================================
    # Logs
    # =====================================================


    def update_logs(self):

        self.logs_updated.emit(
            list(self.logs)
        )



    # =====================================================
    # Thread Control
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


                self.refresh_state()

                self.update_cpu()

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
