"""
core/api.py

XMRigStudio Production Miner API Client.

Handles:
- Summary
- Backend stats
- Config
- Connection status
- Optional HTTP authentication

Compatible with:
- XMRig HTTP API with access-token
- XMRig HTTP API without authentication
"""


from __future__ import annotations


import requests


class MinerAPI:


    def __init__(
        self,
        host="127.0.0.1",
        port=18088,
        token=None
    ):

        self.host = host
        self.port = port

        self.base = (
            f"http://{host}:{port}"
        )

        self.token = token



    def _headers(self):
        """
        Build HTTP headers.

        Only authenticate when a token exists.
        """

        if self.token:

            return {
                "Authorization":
                    f"Bearer {self.token}"
            }

        return {}



    def request(
        self,
        endpoint
    ):

        try:

            response = requests.get(

                self.base + endpoint,

                headers=self._headers(),

                timeout=3

            )


            response.raise_for_status()


            return response.json()



        except requests.exceptions.ConnectionError:

            return {
                "error":
                    "XMRig API unavailable"
            }


        except requests.exceptions.Timeout:

            return {
                "error":
                    "XMRig API timeout"
            }


        except Exception as exc:

            return {
                "error":
                    str(exc)
            }



    # ==========================
    # XMRig endpoints
    # ==========================


    def summary(self):

        return self.request(
            "/2/summary"
        )



    def backends(self):

        return self.request(
            "/2/backends"
        )



    def config(self):

        return self.request(
            "/2/config"
        )



    def connection(self):

        data = self.summary()

        if "error" in data:

            return {
                "error":
                    data["error"]
            }


        return data.get(
            "connection",
            {}
        )



    def is_online(self):

        """
        Quick API health check.
        """

        data = self.summary()

        return (
            "error" not in data
        )
