"""
core/pool_manager.py

XMRigStudio Production Mining Pool Manager.

Provides:
- Built-in mining pools
- Available ports
- Pool metadata
- UI dropdown support
"""


from __future__ import annotations



class PoolManager:


    DEFAULT_POOLS = {


        "MoneroOcean": {

            "url":
                "gulf.moneroocean.stream",

            "ports": [

                10128,
                20128

            ],

            "tls":

                False

        },


        "SupportXMR": {

            "url":

                "pool.supportxmr.com",

            "ports": [

                3333,
                443

            ],

            "tls":

                True

        },


        "HashVault": {

            "url":

                "pool.hashvault.pro",

            "ports": [

                80,
                443

            ],

            "tls":

                True

        },


        "Monero P2Pool": {

            "url":

                "127.0.0.1",

            "ports": [

                3333

            ],

            "tls":

                False

        }


    }



    def __init__(self):


        self.pools = (

            self.DEFAULT_POOLS.copy()

        )



    # ============================================
    # Names
    # ============================================


    def names(self):


        return list(

            self.pools.keys()

        )



    # ============================================
    # Get Pool
    # ============================================


    def get(

        self,

        name

    ):


        return (

            self.pools.get(

                name,

                {}

            )

        )



    # ============================================
    # Ports
    # ============================================


    def ports(

        self,

        name

    ):


        pool = self.get(

            name

        )


        return pool.get(

            "ports",

            []

        )



    # ============================================
    # URL
    # ============================================


    def url(

        self,

        name

    ):


        pool = self.get(

            name

        )


        return pool.get(

            "url"

        )



    # ============================================
    # TLS
    # ============================================


    def tls(

        self,

        name

    ):


        pool = self.get(

            name

        )


        return pool.get(

            "tls",

            False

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


        self.pools[name] = {


            "url":

                url,


            "ports":

                ports,


            "tls":

                tls


        }



    # ============================================
    # Remove Pool
    # ============================================


    def remove_pool(

        self,

        name

    ):


        if name in self.pools:

            del self.pools[name]
