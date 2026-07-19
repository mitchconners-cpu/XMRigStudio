"""
ui/widgets/hashrate_chart.py

XMRigStudio Production Hashrate Chart.

Displays:
- Current hashrate history
- Rolling hashrate graph
- Lightweight Qt rendering

Used for:
- Dashboard
- Mining statistics

Date Added: 7-15-2026
"""


from collections import deque


from PySide6.QtWidgets import QWidget


from PySide6.QtCore import (
    Qt,
    QPointF
)


from PySide6.QtGui import (
    QPainter,
    QPen
)



class HashrateChart(QWidget):


    def __init__(
        self,
        max_points=120,
        parent=None
    ):

        super().__init__(parent)



        self.setObjectName(
            "hashrateChart"
        )



        self.values = deque(
            maxlen=max_points
        )



        self.max_value = 1



        self.setMinimumHeight(
            220
        )



    # =====================================
    # Add Data
    # =====================================


    def add_hashrate(
        self,
        value
    ):


        try:


            value = float(
                value
            )


            self.values.append(
                value
            )


            self.max_value = max(
                max(self.values),
                1
            )


            self.update()



        except Exception:


            pass



    # =====================================
    # Clear
    # =====================================


    def clear_data(
        self
    ):


        self.values.clear()


        self.max_value = 1


        self.update()



    # =====================================
    # Paint
    # =====================================


    def paintEvent(
        self,
        event
    ):


        painter = QPainter(
            self
        )


        painter.setRenderHint(
            QPainter.Antialiasing
        )



        rect = self.rect()



        width = rect.width()

        height = rect.height()



        if len(self.values) < 2:


            return



        points = []



        step = (

            width /

            (len(self.values)-1)

        )



        for index, value in enumerate(
            self.values
        ):


            x = index * step



            normalized = (

                value /

                self.max_value

            )



            y = height - (

                normalized *

                height

            )



            points.append(
                QPointF(
                    x,
                    y
                )
            )



        pen = QPen(
            Qt.green
        )


        pen.setWidth(
            2
        )


        painter.setPen(
            pen
        )



        for i in range(
            len(points)-1
        ):


            painter.drawLine(

                points[i],

                points[i+1]

            )



        painter.end()
