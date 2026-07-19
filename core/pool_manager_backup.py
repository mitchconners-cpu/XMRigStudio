"""
core/pool_manager.py

XMRigStudio Production Mining Pool Manager.

Features:
- Built-in mining pools
- Custom pools
- Persistent pool storage
- Port validation
- TLS support
- UI dropdown support

Date: 7-15-2026

[chglog]

Current limitations:
✅ Built-in pools work.
❌ Custom pool added in UI will disappear after restart.
❌ No method to export/import pool settings.
❌ No validation for URLs/ports.
❌ PoolSetup cannot easily distinguish:
suggested pools
custom pools
❌ No helper to build "host:port" cleanly.
For the production version, I would replace it with a persistent manager.
This version stores custom pools in:
~/.xmrigstudio/pools.json
and keeps your defaults.

"""

from __future__ import annotations


import json

from pathlib import Path



class PoolManager:


    DEFAULT_POOLS = {


        "MoneroOcean": {

            "url":
                "gulf.moneroocean.stream",

            "ports":
                [
                    10128,
                    20128
                ],

            "tls":
                False

        },


        "SupportXMR": {

            "url":
                "pool.supportxmr.com",

            "ports":
                [
                    3333,
                    443
                ],

            "tls":
                True

        },


        "HashVault": {

            "url":
                "pool.hashvault.pro",

            "ports":
                [
                    80,
                    443
                ],

            "tls":
                True

        },


        "Monero P2Pool": {

            "url":
                "127.0.0.1",

            "ports":
                [
                    3333
                ],

            "tls":
                False

        }

    }



    def __init__(self):


        self.directory = Path.home() / ".xmrigstudio"


        self.directory.mkdir(
            exist_ok=True
        )


        self.file = (

            self.directory /
            "pools.json"

        )


        self.pools = {}


        self.load()



    # ============================================
    # Load
    # ============================================


    def load(self):


        self.pools = dict(
            self.DEFAULT_POOLS
        )


        if self.file.exists():

            try:

                with open(
                    self.file,
                    "r",
                    encoding="utf-8"
                ) as f:

                    custom = json.load(f)


                self.pools.update(
                    custom
                )


            except Exception as exc:

                print(
                    "Pool load error:",
                    exc
                )



    # ============================================
    # Save
    # ============================================


    def save(self):


        custom = {}


        for name, pool in self.pools.items():


            if name not in self.DEFAULT_POOLS:

                custom[name] = pool



        with open(

            self.file,

            "w",

            encoding="utf-8"

        ) as f:


            json.dump(

                custom,

                f,

                indent=4

            )



    # ============================================
    # Names
    # ============================================


    def names(self):


        return list(

            self.pools.keys()

        )



    # ============================================
    # Get
    # ============================================


    def get(

        self,

        name

    ):


        return self.pools.get(

            name,

            {}

        )



    # ============================================
    # URL
    # ============================================


    def url(

        self,

        name

    ):


        return self.get(name).get(

            "url",

            ""

        )



    # ============================================
    # Ports
    # ============================================


    def ports(

        self,

        name

    ):


        return self.get(name).get(

            "ports",

            []

        )



    # ============================================
    # TLS
    # ============================================


    def tls(

        self,

        name

    ):


        return self.get(name).get(

            "tls",

            False

        )



    # ============================================
    # Build Endpoint
    # ============================================


    def endpoint(

        self,

        name,

        port

    ):


        host = self.url(

            name

        )


        return (

            f"{host}:{port}"

        )



    # ============================================
    # Add Custom Pool
    # ============================================


    def add_pool(

        self,

        name,

        url,

        ports,

        tls=False

    ):


        if not name:

            raise ValueError(
                "Pool name required"
            )


        if not url:

            raise ValueError(
                "Pool URL required"
            )


        if not ports:

            raise ValueError(
                "At least one port required"
            )


        ports = [

            int(p)

            for p in ports

        ]



        self.pools[name] = {


            "url":
                url.strip(),


            "ports":
                ports,


            "tls":
                bool(tls)

        }


        self.save()



    # ============================================
    # Remove
    # ============================================


    def remove_pool(

        self,

        name

    ):


        if name in self.DEFAULT_POOLS:

            return False



        if name in self.pools:

            del self.pools[name]


            self.save()


            return True



        return False



    # ============================================
    # Custom Detection
    # ============================================


    def is_custom(

        self,

        name

    ):


        return name not in self.DEFAULT_POOLS
