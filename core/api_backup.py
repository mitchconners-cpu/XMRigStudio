"""
core/api.py

XMRigStudio Production XMRig HTTP API Client.

Supports:
- XMRig 6.x HTTP API
- Authentication
- Miner status
- Hashrate
- CPU backend data
- Pool information
- Config retrieval
Date added: 7-15-2026
"""

"""
core/api.py

XMRigStudio Production XMRig API Client.

Handles:
- Summary stats
- CPU backend stats
- Miner config
- Connection information

Date: 7-15-2026
"""

from __future__ import annotations


import json
import urllib.request
import urllib.error



class MinerAPI:


    def __init__(
        self,
        host="127.0.0.1",
        port=18088
    ):


        self.base_url = (
            f"http://{host}:{port}"
        )



    # =====================================================
    # HTTP Request
    # =====================================================


    def request(
        self,
        endpoint
    ):


        url = (
            self.base_url
            +
            endpoint
        )


        try:


            with urllib.request.urlopen(
                url,
                timeout=3
            ) as response:


                data = response.read()


            return json.loads(
                data.decode(
                    "utf-8"
                )
            )


        except urllib.error.URLError:


            return {}


        except Exception:


            return {}



    # =====================================================
    # Summary
    # =====================================================


    def summary(self):


        return self.request(

            "/2/summary"

        )



    # =====================================================
    # Backends
    # =====================================================


    def backends(self):


        return self.request(

            "/2/backends"

        )



    # =====================================================
    # Config
    # =====================================================


    def config(self):


        return self.request(

            "/2/config"

        )



    # =====================================================
    # Connection helper
    # =====================================================


    def connection(self):


        summary = self.summary()


        if not summary:

            return {}



        return summary.get(

            "connection",

            {}

        )



    # =====================================================
    # Hashrate helper
    # =====================================================


    def hashrate(self):


        summary = self.summary()


        if not summary:

            return 0



        total = summary.get(

            "hashrate",

            {}

        )


        if isinstance(
            total,
            dict
        ):


            return total.get(

                "total",

                [0]

            )[0]



        return 0
