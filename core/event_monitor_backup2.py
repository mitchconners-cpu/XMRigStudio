"""
core/event_monitor.py

XMRigStudio Mining Event Monitor.

Reads xmrig.log and emits mining events.

Events:
- new job
- accepted shares
- rejected shares
- pool errors
- connection changes

Stores events into SQLite.

Date added: 7-16-2026
"""

from __future__ import annotations


import time


from pathlib import Path


from PySide6.QtCore import (
    QThread,
    Signal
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
    # Database helper
    # =====================================================


    def save_event(
        self,
        event_type,
        message
    ):

        if self.database:

            try:

                self.database.add_event(
                    event_type,
                    message
                )

            except Exception as exc:

                print(
                    f"Database event save error: {exc}"
                )



    # =====================================================
    # Thread
    # =====================================================


    def run(self):

        if not self.logfile.exists():

            self.event_received.emit(
                {
                    "type": "error",
                    "message": "xmrig.log not found"
                }
            )

            return



        with open(
            self.logfile,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:


            file.seek(
                0,
                2
            )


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



    # =====================================================
    # Event Parser
    # =====================================================


    def parse_event(
        self,
        line
    ):


        timestamp = time.strftime(
            "%H:%M:%S"
        )



        event = None



        if "new job from" in line:


            event = {
                "type": "job",
                "time": timestamp,
                "message": line
            }



        elif "accepted" in line:


            event = {
                "type": "accepted",
                "time": timestamp,
                "message": line
            }



        elif "rejected" in line:


            event = {
                "type": "rejected",
                "time": timestamp,
                "message": line
            }



        elif "read error" in line:


            event = {
                "type": "pool_error",
                "time": timestamp,
                "message": line
            }



        elif "use pool" in line:


            event = {
                "type": "connected",
                "time": timestamp,
                "message": line
            }



        if event:


            self.save_event(
                event["type"],
                event["message"]
            )


            self.event_received.emit(
                event
            )



    def stop(self):

        self.running = False

        self.wait()
