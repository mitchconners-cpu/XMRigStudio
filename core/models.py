"""
core/models.py

XMRigStudio Production Data Models.

Purpose:
- Normalize XMRig API responses
- Provide stable GUI dictionaries
- Keep UI independent from XMRig JSON
- Prevent list/dict Qt conversion crashes
- Provide database-safe values

Date: 7-16-2026
"""

from __future__ import annotations


from dataclasses import dataclass, field
from typing import Any



# =========================================================
# CPU
# =========================================================


@dataclass
class CPUStats:


    name: str = "CPU"

    threads: int = 0

    hashrate: float = 0.0

    algorithm: str = "--"

    memory: str = "--"

    huge_pages: Any = "--"

    assembly: Any = "--"

    aes: Any = "--"



    @classmethod
    def from_xmrig(
        cls,
        data: dict
    ):


        if not isinstance(data, dict):

            return cls()



        hr = data.get(
            "hashrate",
            0
        )


        if isinstance(hr, list):

            hr = (
                hr[0]
                if hr
                else 0
            )



        try:

            hr = float(hr)

        except Exception:

            hr = 0.0



        threads = data.get(
            "threads",
            []
        )


        if isinstance(
            threads,
            list
        ):

            thread_count = len(
                threads
            )

        else:

            thread_count = int(
                threads or 0
            )



        memory = data.get(
            "memory",
            0
        )


        if isinstance(
            memory,
            (int,float)
        ):

            memory_text = (
                f"{memory / 1024 / 1024:.1f} MB"
            )

        else:

            memory_text = str(
                memory
            )



        return cls(

            name=data.get(
                "brand",
                data.get(
                    "profile",
                    "CPU"
                )
            ),


            threads=thread_count,


            hashrate=hr,


            algorithm=data.get(
                "algo",
                "--"
            ),


            memory=memory_text,


            huge_pages=data.get(
                "hugepages",
                "--"
            ),


            assembly=data.get(
                "asm",
                "--"
            ),


            aes=data.get(
                "hw-aes",
                "--"
            )
        )



    def gui_dict(self):

        return {


            "name":
                self.name,


            "threads":
                self.threads,


            "hashrate":
                self.hashrate,


            "algorithm":
                self.algorithm,


            "algo":
                self.algorithm,


            "memory":
                self.memory,


            "hugepages":
                self.huge_pages,


            "asm":
                self.assembly,


            "aes":
                self.aes,


            "hw-aes":
                self.aes
        }





# =========================================================
# POOL
# =========================================================


@dataclass
class PoolStats:


    pool: str = "-"

    wallet: str = "-"

    worker: str = "-"

    tls: bool = False

    algorithm: str = "-"

    difficulty: int = 0

    ping: int = 0

    accepted: int = 0

    rejected: int = 0



    @classmethod
    def from_xmrig(
        cls,
        data: dict
    ):


        if not isinstance(
            data,
            dict
        ):

            return cls()



        return cls(

            pool=data.get(
                "pool",
                data.get(
                    "url",
                    "-"
                )
            ),


            wallet=data.get(
                "user",
                "-"
            ),


            worker=data.get(
                "rig-id",
                "-"
            ),


            tls=bool(
                data.get(
                    "tls",
                    False
                )
            ),


            algorithm=data.get(
                "algo",
                "-"
            ),


            difficulty=int(
                data.get(
                    "diff",
                    0
                )
            ),


            ping=int(
                data.get(
                    "ping",
                    0
                )
            ),


            accepted=int(
                data.get(
                    "accepted",
                    0
                )
            ),


            rejected=int(
                data.get(
                    "rejected",
                    0
                )
            )
        )



    def gui_dict(self):

        return {


            "pool":
                self.pool,


            "wallet":
                self.wallet,


            "worker":
                self.worker,


            "tls":
                self.tls,


            "algo":
                self.algorithm,


            "diff":
                self.difficulty,


            "ping":
                self.ping,


            "accepted":
                self.accepted,


            "rejected":
                self.rejected

        }





# =========================================================
# SUMMARY
# =========================================================


@dataclass
class MinerSummary:


    hashrate: float = 0.0

    uptime: int = 0

    accepted: int = 0

    rejected: int = 0



    @classmethod
    def from_xmrig(
        cls,
        data: dict
    ):


        if not isinstance(
            data,
            dict
        ):

            return cls()



        rate = 0


        hr = data.get(
            "hashrate",
            {}
        )


        if isinstance(
            hr,
            dict
        ):


            rate = hr.get(
                "total",
                0
            )


            if isinstance(
                rate,
                list
            ):

                rate = rate[0] if rate else 0



        results=data.get(
            "results",
            {}
        )



        return cls(

            hashrate=float(rate or 0),


            uptime=int(
                data.get(
                    "uptime",
                    0
                )
            ),


            accepted=int(
                results.get(
                    "shares_good",
                    0
                )
            ) if isinstance(results,dict)
            else 0,


            rejected=int(
                results.get(
                    "shares_bad",
                    0
                )
            ) if isinstance(results,dict)
            else 0
        )



    def gui_dict(self):

        return {

            "hashrate":
                self.hashrate,

            "uptime":
                self.uptime,

            "accepted":
                self.accepted,

            "rejected":
                self.rejected
        }





# =========================================================
# CONNECTION
# =========================================================


@dataclass
class ConnectionStatus:


    online: bool = False

    message: str = "Offline"



    def gui_dict(self):

        return {

            "online":
                self.online,

            "message":
                self.message
        }
