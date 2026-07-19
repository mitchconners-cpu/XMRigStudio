"""
ui/widgets.py

Reusable XMRigStudio GUI widgets.
"""


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel
)


from PySide6.QtCore import Qt



class MetricCard(QWidget):


    def __init__(
        self,
        title,
        value="0",
        parent=None
    ):

        super().__init__(parent)


        layout = QVBoxLayout()



        self.title = QLabel(
            title
        )


        self.title.setAlignment(
            Qt.AlignCenter
        )



        self.value = QLabel(
            value
        )


        self.value.setAlignment(
            Qt.AlignCenter
        )



        layout.addWidget(
            self.title
        )


        layout.addWidget(
            self.value
        )


        self.setLayout(
            layout
        )



    def set_value(
        self,
        value
    ):

        self.value.setText(
            str(value)
        )
