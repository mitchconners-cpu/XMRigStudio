"""
core/apikey.py

Debug version of the XMRig API client.

Prints every request and every response so API issues can be diagnosed.
"""

from __future__ import annotations

import requests
from requests.adapters import HTTPAdapter


class MinerAPI:

    def __init__(
        self,
        host="127.0.0.1",
        port=18088,
        token=None,
        timeout=5,
    ):

        self.host = host
        self.port = port
        self.token = token
        self.timeout = timeout

        self.base = f"http://{host}:{port}"

        self.session = requests.Session()
        self.session.mount(
            "http://",
            HTTPAdapter(pool_connections=1, pool_maxsize=1)
        )

    def _headers(self):

        headers = {
            "Accept": "application/json"
        }

        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"

        return headers

    def request(self, endpoint):

        url = self.base + endpoint

        print(f"\nGET {url}")

        try:

            response = self.session.get(
                url,
                headers=self._headers(),
                timeout=self.timeout,
            )

            print("Status:", response.status_code)

            if response.status_code == 401:
                return {
                    "error": "Unauthorized",
                    "status": 401,
                    "body": response.text,
                }

            if response.status_code == 404:
                return {
                    "error": "Endpoint not found",
                    "status": 404,
                }

            response.raise_for_status()

            try:
                data = response.json()
            except Exception:
                return {
                    "error": "Invalid JSON",
                    "status": response.status_code,
                    "body": response.text,
                }

            return data

        except requests.exceptions.ConnectionError as exc:
            return {
                "error": "Connection Error",
                "details": str(exc),
            }

        except requests.exceptions.Timeout as exc:
            return {
                "error": "Timeout",
                "details": str(exc),
            }

        except Exception as exc:
            return {
                "error": str(exc),
            }

    def summary(self):
        return self.request("/2/summary")

    def backends(self):
        return self.request("/2/backends")

    def config(self):
        return self.request("/2/config")

    def connection(self):
        return self.request("/2/connection")

    def benchmark(self):
        return self.request("/2/benchmark")

    def health(self):
        return self.request("/2/health")

    def is_online(self):
        data = self.summary()
        return "error" not in data
