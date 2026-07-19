"""
core/miner_control.py

XMRigStudio Miner Process Controller.

Handles:
- Start miner
- Stop miner
- Restart miner
- Process detection
- Cross-platform executable discovery
"""

from __future__ import annotations


import os
import signal
import subprocess
import shutil
import time

from pathlib import Path



class MinerControl:


    def __init__(
        self,
        executable=None
    ):

        self.process = None


        self.executable = (
            executable
            or
            self.find_xmrig()
        )



    # =================================================
    # Locate XMRig
    # =================================================


    def find_xmrig(self):


        base = (
            Path(__file__)
            .parent
            .parent
        )


        candidates = [

            base / "xmrig",

            base / "xmrig.exe",

            base / "bin" / "xmrig",

            Path("/opt/homebrew/bin/xmrig"),

            Path("/usr/bin/xmrig"),

            Path.home()
            /
            "xmrig"
            /
            "xmrig"

        ]



        for path in candidates:


            if path.exists():

                return str(path)



        system = shutil.which(
            "xmrig"
        )


        if system:

            return system



        return None



    # =================================================
    # Status
    # =================================================


    def is_running(self):


        if self.process is None:

            return False



        return (
            self.process.poll()
            is None
        )



    # =================================================
    # Start
    # =================================================


    def start(
        self,
        config_path="~/xmrig-magaer/xmrig2/config/config.json"
    ):


        if self.is_running():

            return {

                "success": False,

                "message":
                    "Miner already running"

            }



        if not self.executable:


            return {

                "success": False,

                "message":
                    "XMRig executable not found"

            }



        config = Path(
            config_path
        )



        if not config.exists():


            return {

                "success": False,

                "message":
                    "config.json missing"

            }



        try:


            self.process = subprocess.Popen(

                [

                    self.executable,

                    "-c",

                    str(config)

                ],

                stdout=subprocess.PIPE,

                stderr=subprocess.STDOUT,

                text=True

            )



            return {

                "success": True,

                "message":
                    "Mining started",

                "pid":
                    self.process.pid

            }



        except Exception as exc:


            return {

                "success": False,

                "message":
                    str(exc)

            }



    # =================================================
    # Stop
    # =================================================


    def stop(self):


        if not self.is_running():


            return {

                "success": False,

                "message":
                    "Miner not running"

            }



        try:


            if os.name == "nt":

                self.process.terminate()


            else:

                os.kill(

                    self.process.pid,

                    signal.SIGTERM

                )



            self.process.wait(
                timeout=5
            )



            return {

                "success": True,

                "message":
                    "Mining stopped"

            }



        except Exception as exc:


            return {

                "success": False,

                "message":
                    str(exc)

            }



    # =================================================
    # Restart
    # =================================================


    def restart(self):


        self.stop()


        time.sleep(
            2
        )


        return self.start()



    # =================================================
    # Info
    # =================================================


    def info(self):


        return {

            "running":
                self.is_running(),

            "executable":
                self.executable,

            "pid":
                (
                    self.process.pid
                    if self.process
                    else None
                )

        }
