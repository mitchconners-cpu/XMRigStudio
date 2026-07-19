"""
core/api.py

XMRigStudio Production Miner API Client v5.

Responsibilities:
- XMRig HTTP API communication
- Authentication
- Thread-safe requests
- Response caching
- Summary retrieval
- Backend retrieval
- Pool information
- Config retrieval
- Connection state

Architecture:
- One network request per endpoint
- Cached transformations
- UI-safe responses
- No duplicate polling

Compatible:
- XMRig 6.x
- Local HTTP API
- Bearer authentication

Date:
7-17-2026
"""


from __future__ import annotations


import json
import threading
import time


from pathlib import Path


import requests



class MinerAPI:


    def __init__(
        self,
        host="127.0.0.1",
        port=18088,
        token="xmrigstudio",
        timeout=3,
        config_path=None,
    ):


        self.host = host

        self.port = port

        self.token = token

        self.timeout = timeout


        self.config_path = (

            Path(config_path)

            if config_path

            else Path.home()
            /
            "xmrig"
            /
            "config.json"

        )


        self.base_url = (
            f"http://{self.host}:{self.port}"
        )


        self.session = requests.Session()


        self.lock = threading.RLock()


        self.online = False

        self.last_error = None


        self.cache = {

            "summary": {},

            "backends": {},

            "config": {},

        }


        self.cache_time = {

            "summary": 0,

            "backends": 0,

            "config": 0,

        }



    # =====================================================
    # Headers
    # =====================================================


    def headers(self):


        headers = {


            "Accept":
                "application/json",


            "User-Agent":
                "XMRigStudio"

        }



        if self.token:


            headers["Authorization"] = (

                f"Bearer {self.token}"

            )



        return headers



    # =====================================================
    # Request Layer
    # =====================================================


    def request(
        self,
        endpoint,
        cache_key=None
    ):


        url = (

            self.base_url

            +
            endpoint

        )


        try:


            with self.lock:


                response = self.session.get(

                    url,

                    headers=self.headers(),

                    timeout=self.timeout

                )


            if response.status_code == 401:


                self.online = False

                self.last_error = (

                    "401 Unauthorized - invalid API token"

                )


                return {

                    "error":
                        self.last_error

                }



            response.raise_for_status()



            data = response.json()



            with self.lock:


                self.online = True

                self.last_error = None



                if cache_key:


                    self.cache[cache_key] = data


                    self.cache_time[cache_key] = time.time()



            return data



        except requests.exceptions.ConnectionError:


            self.online = False


            self.last_error = (

                "XMRig API offline"

            )


        except requests.exceptions.Timeout:


            self.online = False


            self.last_error = (

                "XMRig API timeout"

            )


        except Exception as exc:


            self.last_error = str(exc)



        return {

            "error":
                self.last_error

        }



    # =====================================================
    # Raw Endpoints
    # =====================================================


    def summary(self):


        return self.request(

            "/2/summary",

            "summary"

        )



    def backends(self):


        return self.request(

            "/2/backends",

            "backends"

        )



    def config(self):


        return self.request(

            "/2/config",

            "config"

        )



    # =====================================================
    # Cached Data
    # =====================================================


    def cached(
        self,
        key
    ):


        with self.lock:


            return self.cache.get(

                key,

                {}

            )



    # =====================================================
    # Pool Config From Disk
    # =====================================================


    def pool_config(self):


        try:


            if not self.config_path.exists():

                return {}



            with open(

                self.config_path,

                "r",

                encoding="utf-8"

            ) as file:


                data = json.load(file)



            pools = data.get(

                "pools",

                []

            )



            if not pools:


                return {}



            pool = pools[0]



            return {


                "wallet":

                    str(
                        pool.get(
                            "user",
                            "-"
                        )
                    ),


                "worker":

                    str(
                        pool.get(
                            "rig-id",
                            "-"
                        )
                    ),


                "tls":

                    bool(
                        pool.get(
                            "tls",
                            False
                        )
                    )

            }



        except Exception:


            return {}



    # =====================================================
    # CPU
    # =====================================================


    def cpu_stats(self):


        data = self.cached(
            "backends"
        )


        if not data:


            data = self.backends()



        if "error" in data:


            return data



        backends = data.get(

            "backends",

            []

        )



        if isinstance(

            backends,

            list

        ):


            for backend in backends:


                if (

                    isinstance(
                        backend,
                        dict
                    )

                    and

                    backend.get("type")

                    ==
                    "cpu"

                ):

                    return backend



        return {}



    # =====================================================
    # Pool
    # =====================================================


    def pool_stats(self):


        summary = self.cached(
            "summary"
        )


        if not summary:


            summary = self.summary()



        if "error" in summary:


            return summary



        connection = summary.get(

            "connection",

            {}

        )



        results = summary.get(

            "results",

            {}

        )



        pool = {


            "pool":

                str(
                    connection.get(
                        "pool",
                        "-"
                    )
                ),


            "ip":

                str(
                    connection.get(
                        "ip",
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
                    summary.get(
                        "algo",
                        "-"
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



        pool.update(

            self.pool_config()

        )


        return pool



    # =====================================================
    # Connection State
    # =====================================================


    def connection(self):


        return {


            "online":
                self.online,


            "message":

                (

                    "Connected"

                    if self.online

                    else

                    self.last_error
                    or
                    "Offline"

                )

        }



    def is_online(self):


        return self.online



    # =====================================================
    # Cleanup
    # =====================================================


    def close(self):


        try:


            self.session.close()



        except Exception:


            pass
