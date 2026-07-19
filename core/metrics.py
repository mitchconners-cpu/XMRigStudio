"""
core/metrics.py

XMRigStudio Production Metrics Engine.

Tracks:
- Hashrate history
- Share history
- Worker performance
- 1 hour analytics
- 12 hour analytics
- 24 hour analytics
- Graph data
"""

from __future__ import annotations


from collections import deque
from datetime import datetime, timedelta



class MetricsManager:


    def __init__(
        self,
        max_points=8640
    ):

        # 24 hours at 10 second intervals

        self.hashrate_history = deque(
            maxlen=max_points
        )


        self.share_history = deque(
            maxlen=max_points
        )


        self.worker_history = {}



    # =================================================
    # Update Metrics
    # =================================================


    def update(
        self,
        summary
    ):

        now = datetime.now()


        hashrate = (
            summary
            .get(
                "hashrate",
                {}
            )
            .get(
                "total",
                [0]
            )[0]
        )


        results = summary.get(
            "results",
            {}
        )


        accepted = results.get(
            "shares_good",
            0
        )


        total = results.get(
            "shares_total",
            0
        )


        rejected = max(
            total - accepted,
            0
        )


        worker = summary.get(
            "worker_id",
            "default"
        )


        self.hashrate_history.append(
            {
                "time": now,
                "hashrate": hashrate
            }
        )


        self.share_history.append(
            {
                "time": now,
                "accepted": accepted,
                "rejected": rejected
            }
        )


        if worker not in self.worker_history:

            self.worker_history[worker] = []


        self.worker_history[worker].append(
            {
                "time": now,
                "hashrate": hashrate,
                "shares": accepted
            }
        )



    # =================================================
    # Time Filtering
    # =================================================


    def _since(
        self,
        hours
    ):

        return (
            datetime.now()
            -
            timedelta(
                hours=hours
            )
        )



    # =================================================
    # Hashrate Averages
    # =================================================


    def average_hashrate(
        self,
        hours
    ):

        cutoff = self._since(
            hours
        )


        values = [

            item["hashrate"]

            for item in self.hashrate_history

            if item["time"] >= cutoff

        ]


        if not values:

            return 0


        return (
            sum(values)
            /
            len(values)
        )



    # =================================================
    # Share Analytics
    # =================================================


    def share_stats(
        self,
        hours
    ):

        cutoff = self._since(
            hours
        )


        accepted = 0
        rejected = 0


        for item in self.share_history:


            if item["time"] >= cutoff:

                accepted += item["accepted"]

                rejected += item["rejected"]



        return {

            "accepted": accepted,

            "rejected": rejected

        }



    def shares(self):

        return {

            "1h":
                self.share_stats(1),

            "12h":
                self.share_stats(12),

            "24h":
                self.share_stats(24)

        }



    # =================================================
    # Graph Data
    # =================================================


    def graph_data(self):

        return [

            item["hashrate"]

            for item in self.hashrate_history

        ]



    # =================================================
    # Worker Metrics
    # =================================================


    def workers(self):

        output = []


        for name, history in self.worker_history.items():


            if not history:

                continue



            avg = (

                sum(
                    x["hashrate"]
                    for x in history
                )

                /

                len(history)

            )


            shares = sum(

                x["shares"]

                for x in history

            )


            output.append(

                {

                    "worker": name,

                    "shares": shares,

                    "average_hashrate": avg

                }

            )


        return output



    # =================================================
    # Complete Payload
    # =================================================


    def export(self):

        return {

            "hashrate": {

                "1h":
                    self.average_hashrate(1),

                "12h":
                    self.average_hashrate(12),

                "24h":
                    self.average_hashrate(24)

            },


            "shares":
                self.shares(),


            "graph":
                self.graph_data(),


            "workers":
                self.workers()

        }
