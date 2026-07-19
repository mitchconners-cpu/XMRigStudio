"""
ui/mining_events.py

Mining Event History Viewer.

Date added: 7-16-2026
[chglog]

"""


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QTableWidget,
    QTableWidgetItem
)




class MiningEventsPage(QWidget):


    def __init__(
        self,
        event_monitor,
        parent=None
    ):

        super().__init__(parent)


        self.event_monitor = event_monitor


        self.setup_ui()


        self.load_history()



        self.event_monitor.event_received.connect(
            self.add_event
        )




    def setup_ui(self):

        layout = QVBoxLayout(
            self
        )


        self.table = QTableWidget()


        self.table.setColumnCount(
            3
        )


        self.table.setHorizontalHeaderLabels(
            [
                "Time",
                "Type",
                "Event"
            ]
        )


        layout.addWidget(
            self.table
        )



    def load_history(self):

        db = self.event_monitor.database


        if not db:

            return



        for row in db.get_events():

            self.table.insertRow(
                self.table.rowCount()
            )


            for col,value in enumerate(row):

                self.table.setItem(
                    self.table.rowCount()-1,
                    col,
                    QTableWidgetItem(
                        str(value)
                    )
                )




    def add_event(
        self,
        event
    ):


        row = self.table.rowCount()


        self.table.insertRow(
            row
        )


        self.table.setItem(
            row,
            0,
            QTableWidgetItem(
                event.get(
                    "time",
                    ""
                )
            )
        )


        self.table.setItem(
            row,
            1,
            QTableWidgetItem(
                event.get(
                    "type",
                    ""
                )
            )
        )


        self.table.setItem(
            row,
            2,
            QTableWidgetItem(
                event.get(
                    "message",
                    ""
                )
            )
        )


        self.table.scrollToBottom()
