"""
core/cache.py

XMRigStudio Production Data Cache.

Stores:
- latest miner summary
- CPU stats
- pool stats
- config
- connection status
- logs

Purpose:
- reduce API calls
- prevent GUI blocking
- provide thread-safe data access

"""

from __future__ import annotations


import threading

from datetime import datetime



class MinerCache:


    def __init__(self):


        self.lock = threading.RLock()


        self.data = {

            "summary": {},

            "cpu": {},

            "pool": {},

            "config": {},

            "status": {

                "online": False,

                "message":
                    "Starting"

            },

            "logs": []

        }


        self.updated = {}



    # =====================================================
    # Internal helpers
    # =====================================================

    def _set(
        self,
        key,
        value
    ):

        with self.lock:


            self.data[key] = value


            self.updated[key] = (
                datetime.now()
            )



    def _get(
        self,
        key
    ):

        with self.lock:


            return self.data.get(
                key,
                {}
            )



    # =====================================================
    # Setters
    # =====================================================

    def set_summary(
        self,
        data
    ):

        self._set(
            "summary",
            data
        )



    def set_cpu(
        self,
        data
    ):

        self._set(
            "cpu",
            data
        )



    def set_pool(
        self,
        data
    ):

        self._set(
            "pool",
            data
        )



    def set_config(
        self,
        data
    ):

        self._set(
            "config",
            data
        )



    def set_status(
        self,
        data
    ):

        self._set(
            "status",
            data
        )



    def set_logs(
        self,
        data
    ):

        self._set(
            "logs",
            data
        )



    # =====================================================
    # Getters
    # =====================================================


    def summary(self):

        return self._get(
            "summary"
        )



    def cpu(self):

        return self._get(
            "cpu"
        )



    def pool(self):

        return self._get(
            "pool"
        )



    def config(self):

        return self._get(
            "config"
        )



    def status(self):

        return self._get(
            "status"
        )



    def logs(self):

        return self._get(
            "logs"
        )



    # =====================================================
    # Utilities
    # =====================================================


    def timestamp(
        self,
        key
    ):


        with self.lock:


            return self.updated.get(
                key
            )



    def clear(self):


        with self.lock:

            for key in self.data:

                if isinstance(
                    self.data[key],
                    dict
                ):

                    self.data[key].clear()

                elif isinstance(
                    self.data[key],
                    list
                ):

                    self.data[key].clear()
