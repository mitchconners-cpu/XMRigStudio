"""
core/event_monitor.py

XMRigStudio Production Mining Event Monitor.

Handles:
- XMRig log monitoring
- Mining event detection
- SQLite persistence
- Live GUI event signals

Events:
- new jobs
- accepted shares
- rejected shares
- pool connections
- pool failures
"""

from __future__ import annotations


import time
from pathlib import Path


from PySide6.QtCore import (
    QThread,
    Signal,
)



class MinerEventMonitor(QThread):


    event_received = Signal(dict)



    def __init__(
        self,
        logfile,
        database=None,
        parent=None
    ):

        super().__init__(parent)


        self.logfile = Path(
            logfile
        )


        self.database = database


        self.running = True



    # =====================================================
    # Thread
    # =====================================================

    def run(self):


        if not self.logfile.exists():

            self.emit_event(

                {
                    "type":
                        "error",

                    "message":
                        "xmrig.log not found",

                    "time":
                        self.timestamp()
                }

            )

            return



        try:


            with open(
                self.logfile,
                "r",
                encoding="utf-8",
                errors="ignore"
            ) as file:


                #
                # IMPORTANT:
                # Read existing logs
                #

                file.seek(0)



                while self.running:


                    line = file.readline()



                    if not line:


                        time.sleep(
                            0.25
                        )

                        continue



                    self.parse_event(
                        line.strip()
                    )



        except Exception as exc:


            self.emit_event(

                {
                    "type":
                        "error",

                    "message":
                        str(exc),

                    "time":
                        self.timestamp()
                }

            )



    # =====================================================
    # Parser
    # =====================================================


    def parse_event(
        self,
        line
    ):


        if not line:

            return



        lower = line.lower()



        event_type = None



        if (
            "new job" in lower
            or
            "job from" in lower
        ):

            event_type = "job"



        elif (
            "accepted" in lower
        ):

            event_type = "accepted"



        elif (
            "rejected" in lower
        ):

            event_type = "rejected"



        elif (
            "use pool" in lower
            or
            "connected" in lower
        ):

            event_type = "connected"



        elif (
            "connection failed" in lower
            or
            "read error" in lower
            or
            "no active pools" in lower
        ):

            event_type = "pool_error"



        if event_type:


            self.emit_event(

                {

                    "type":
                        event_type,

                    "time":
                        self.timestamp(),

                    "message":
                        line

                }

            )



    # =====================================================
    # Database + GUI
    # =====================================================


    def emit_event(
        self,
        event
    ):


        try:


            if self.database:


                self.database.add_event(

                    event.get(
                        "type",
                        "unknown"
                    ),

                    event.get(
                        "message",
                        ""
                    )

                )


        except Exception as exc:


            print(
                "Event database error:",
                exc
            )



        self.event_received.emit(
            event
        )



    # =====================================================
    # Helpers
    # =====================================================


    def timestamp(self):

        return time.strftime(
            "%H:%M:%S"
        )



    # =====================================================
    # Stop
    # =====================================================


    def stop(self):


        self.running = False


        self.wait()
