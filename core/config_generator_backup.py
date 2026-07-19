"""
core/config_generator.py

XMRigStudio Production Config Generator.

Creates XMRig config.json from UI settings.
"""

from __future__ import annotations

import json
from pathlib import Path

from core.config import AppConfig



class ConfigGenerator:


    DEFAULT_WALLET = (
        "47mL7UvR9XXhru4yDVkFUHb5KrjgXz6h4i1CwD6iuJuxDb18inB9Lu7e4sznETRJG45PLLaHoXjESAHtdtQoirF4DZLPJto"
    )


    DEFAULT_POOL = (
        "gulf.moneroocean.stream:10128"
    )


    DEFAULT_WORKER = (
        "xmrigstudio"
    )



    def __init__(self):

        self.config = AppConfig()



    def generate(

        self,

        wallet=None,

        pool=None,

        worker=None,

        tls=True,

        donate=1

    ):


        wallet = wallet or self.DEFAULT_WALLET

        pool = pool or self.DEFAULT_POOL

        worker = worker or self.DEFAULT_WORKER



        config = {


            "autosave": True,


            "background": False,


            "colors": False,


            "print-time": 60,


            "health-print-time": 60,


            "retries": 5,


            "retry-pause": 5,


            "donate-level": donate,


            "cpu": {

                "enabled": True,

                "huge-pages": True,

                "priority": 5,

                "max-threads-hint": 75

            },


            "opencl": {

                "enabled": False

            },


            "cuda": {

                "enabled": False

            },


            "pools": [

                {

                    "url": pool,

                    "user": wallet,

                    "pass": "x",

                    "rig-id": worker,

                    "keepalive": True,

                    "tls": tls

                }

            ],


            "http": {

                "enabled": True,

                "host":
                    "127.0.0.1",

                "port":
                    18088,

                "access-token":
                    None,

                "restricted":
                    False

            },


            "api": {

                "id": None,

                "worker-id": worker

            }


        }


        self.save(config)


        return config



    def save(self, config):


        path = Path(

            self.config.miner_config_path()

        )


        path.parent.mkdir(

            parents=True,

            exist_ok=True

        )


        with open(

            path,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                config,

                file,

                indent=4

            )


        return str(path)



    def load(self):


        path = Path(

            self.config.miner_config_path()

        )


        if not path.exists():

            return None



        with open(

            path,

            "r",

            encoding="utf-8"

        ) as file:


            return json.load(file)
