"""
core/config.py

XMRigStudio Production Configuration Manager.

Handles:
- User settings
- Miner API settings
- Miner config.json
- Cross-platform storage
- Packaged application support
- Config backups
- Logs directory
"""

from __future__ import annotations


import json
import os
import sys
import shutil


from datetime import datetime
from pathlib import Path



class AppConfig:


    APP_NAME = "XMRigStudio"



    # =====================================================
    # Init
    # =====================================================


    def __init__(self):


        self.config_dir = (
            self.get_config_directory()
        )


        # User application settings

        self.settings_file = (
            self.config_dir /
            "settings.json"
        )


        # XMRig miner configuration

        self.miner_file = (
            self.config_dir /
            "config.json"
        )


        self.logs_dir = (
            self.config_dir /
            "logs"
        )


        self.backup_dir = (
            self.config_dir /
            "backups"
        )


        self.ensure_directories()


        self.data = self.load()


        self.ensure_miner_config()



    # =====================================================
    # Paths
    # =====================================================


    def get_config_directory(self):


        """
        Returns writable storage directory.
        """



        # Development

        if not getattr(
            sys,
            "frozen",
            False
        ):


            return (

                Path(__file__)
                .resolve()
                .parent
                .parent
                /
                "config"

            )



        # macOS application

        if sys.platform == "darwin":


            return (

                Path.home()
                /
                "Library"
                /
                "Application Support"
                /
                self.APP_NAME

            )



        # Windows

        if sys.platform == "win32":


            return (

                Path(
                    os.getenv(
                        "APPDATA",
                        str(Path.home())
                    )
                )
                /
                self.APP_NAME

            )



        # Linux

        return (

            Path.home()
            /
            ".config"
            /
            self.APP_NAME

        )



    # =====================================================
    # Directory Setup
    # =====================================================


    def ensure_directories(self):


        for directory in [

            self.config_dir,

            self.logs_dir,

            self.backup_dir

        ]:


            directory.mkdir(

                parents=True,

                exist_ok=True

            )



    # =====================================================
    # Settings
    # =====================================================


    def load(self):


        if not self.settings_file.exists():


            default = {


                "miner": {


                    "api_host":
                        "127.0.0.1",


                    "api_port":
                        18088


                },


                "application": {


                    "theme":
                        "default"


                }


            }


            self.save(
                default
            )


            return default



        try:


            with open(

                self.settings_file,

                "r",

                encoding="utf-8"

            ) as file:


                return json.load(
                    file
                )



        except Exception:


            return {}



    def save(

        self,

        data=None

    ):


        if data is not None:


            self.data = data



        with open(

            self.settings_file,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                self.data,

                file,

                indent=4

            )



    # =====================================================
    # Settings Access
    # =====================================================


    def get(

        self,

        section,

        key,

        default=None

    ):


        return (

            self.data
            .get(
                section,
                {}
            )
            .get(
                key,
                default
            )

        )



    def set(

        self,

        section,

        key,

        value

    ):


        if section not in self.data:


            self.data[section] = {}



        self.data[section][key] = value


        self.save()



    # =====================================================
    # Miner Config
    # =====================================================


    def ensure_miner_config(self):


        """
        Creates first-run XMRig config.json.
        """


        if self.miner_file.exists():

            return



        default_config = {


            "autosave":

                True,


            "cpu":

                {

                    "enabled":

                        True

                },


            "pools":

                [],


            "donate-level":

                1


        }



        self.write_miner_config(
            default_config
        )



    def read_miner_config(self):


        try:


            with open(

                self.miner_file,

                "r",

                encoding="utf-8"

            ) as file:


                return json.load(
                    file
                )



        except Exception:


            return {}



    def write_miner_config(

        self,

        data

    ):


        with open(

            self.miner_file,

            "w",

            encoding="utf-8"

        ) as file:


            json.dump(

                data,

                file,

                indent=4

            )



    def miner_config_path(self):


        return str(
            self.miner_file
        )



    # =====================================================
    # Backup
    # =====================================================


    def backup_miner_config(self):


        if not self.miner_file.exists():

            return None



        timestamp = datetime.now().strftime(

            "%Y%m%d_%H%M%S"

        )


        backup = (

            self.backup_dir
            /
            f"config_{timestamp}.json"

        )


        shutil.copy2(

            self.miner_file,

            backup

        )


        return str(
            backup
        )



    # =====================================================
    # Helpers
    # =====================================================


    def settings_path(self):


        return str(
            self.settings_file
        )



    def logs_path(self):


        return str(
            self.logs_dir
        )



    def export(self):


        return self.data
