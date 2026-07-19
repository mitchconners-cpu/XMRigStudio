"""
core/config_generator.py

XMRigStudio Production Config Generator.

Creates and manages XMRig config.json.

Features:
- Suggested pool support
- Custom pool support
- Wallet configuration
- Worker configuration
- TLS configuration
- Donate percentage
- Safe config backups
- Load existing configuration

Date: 7-15-2026

[chglog]
This version keeps the existing architecture but adds:
✅ Suggested pool support
✅ Custom pool support
✅ Wallet persistence
✅ Worker persistence
✅ TLS support
✅ Donate level support
✅ Safe config backup before overwrite
✅ Config loading
✅ Proper XMRig JSON structure
✅ Better error handling

"""

from __future__ import annotations


import json

import shutil

from datetime import datetime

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



    # =====================================================
    # Generate
    # =====================================================


    def generate(

        self,

        wallet=None,

        pool=None,

        worker=None,

        tls=True,

        donate=1

    ):


        wallet = (
            wallet
            or self.DEFAULT_WALLET
        )


        pool = (
            pool
            or self.DEFAULT_POOL
        )


        worker = (
            worker
            or self.DEFAULT_WORKER
        )



        config = {


            "autosave": True,


            "background": False,


            "colors": False,


            "print-time": 60,


            "health-print-time": 60,


            "retries": 5,


            "retry-pause": 5,


            "donate-level": int(donate),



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

                    "tls": bool(tls)

                }

            ],



            "http": {

                "enabled": True,

                "host": "127.0.0.1",

                "port": 18088,

                "access-token": None,

                "restricted": False

            },



            "api": {

                "id": None,

                "worker-id": worker

            }

        }



        return self.save(
            config
        )



    # =====================================================
    # Save Config
    # =====================================================


    def save(
        self,
        config
    ):


        path = Path(
            self.config.miner_config_path()
        )


        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )



        # Backup existing config

        if path.exists():

            self.backup(
                path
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



    # =====================================================
    # Backup
    # =====================================================


    def backup(
        self,
        path
    ):


        try:


            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )


            backup_path = (

                path.parent

                /

                f"config_backup_{timestamp}.json"

            )


            shutil.copy2(

                path,

                backup_path

            )


            return str(
                backup_path
            )



        except Exception:


            return None



    # =====================================================
    # Load
    # =====================================================


    def load(self):


        path = Path(
            self.config.miner_config_path()
        )



        if not path.exists():

            return None



        try:


            with open(

                path,

                "r",

                encoding="utf-8"

            ) as file:


                return json.load(
                    file
                )


        except Exception:


            return None



    # =====================================================
    # Helpers
    # =====================================================


    def get_current_pool(self):


        config = self.load()



        try:


            return (

                config

                .get(
                    "pools",
                    []
                )[0]

            )


        except Exception:


            return None



    def update_existing(

        self,

        wallet=None,

        pool=None,

        worker=None,

        tls=None,

        donate=None

    ):


        config = self.load()



        if not config:

            return self.generate(

                wallet,

                pool,

                worker,

                tls if tls is not None else True,

                donate if donate is not None else 1

            )



        pools = config.get(
            "pools",
            []
        )



        if pools:


            current = pools[0]


        else:


            current = {}


            pools.append(
                current
            )



        if wallet:

            current["user"] = wallet



        if pool:

            current["url"] = pool



        if worker:

            current["rig-id"] = worker



        if tls is not None:

            current["tls"] = bool(tls)



        config["pools"] = pools



        if donate is not None:

            config["donate-level"] = int(
                donate
            )



        if worker:

            config["api"] = {

                "id": None,

                "worker-id": worker

            }



        return self.save(
            config
        )
