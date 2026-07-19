"""
core/scheduler.py

XMRigStudio Poll Scheduler.

Controls:
- summary interval
- cpu interval
- pool interval
- config interval
- database interval

"""

from __future__ import annotations


import time



class PollScheduler:


    def __init__(self):


        now = time.monotonic()


        self.tasks = {


            "summary": {

                "interval": 1,

                "last": now

            },


            "cpu": {

                "interval": 3,

                "last": now

            },


            "pool": {

                "interval": 5,

                "last": now

            },


            "config": {

                "interval": 30,

                "last": now

            },


            "database": {

                "interval": 60,

                "last": now

            }

        }



    # =====================================================
    # Check task
    # =====================================================


    def ready(
        self,
        name
    ):


        task = self.tasks.get(
            name
        )


        if not task:

            return False



        now = time.monotonic()



        if (
            now -
            task["last"]
            >=
            task["interval"]
        ):


            task["last"] = now


            return True



        return False



    # =====================================================
    # Force refresh
    # =====================================================


    def force(
        self,
        name
    ):


        if name in self.tasks:


            self.tasks[name][
                "last"
            ] = 0



    # =====================================================
    # Modify intervals
    # =====================================================


    def set_interval(
        self,
        name,
        seconds
    ):


        if name in self.tasks:


            self.tasks[name][
                "interval"
            ] = seconds



    # =====================================================
    # Debug
    # =====================================================


    def status(self):


        return {

            key: value["interval"]

            for key,value

            in self.tasks.items()

        }
