"""
ui/base_page.py

XMRigStudio Shared UI Foundation v2.

Provides:
- Consistent page layout
- Responsive sizing rules
- Centered page titles
- Common margins and spacing
- Overflow prevention
- Shared content container
- Future UI expansion point

All major application pages should inherit this.

Example:

class PoolPage(BasePage):

    def __init__(self):
        super().__init__(
            "Pool Information"
        )

"""

from __future__ import annotations


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QSizePolicy,
    QScrollArea,
    QFrame,
)

from PySide6.QtCore import Qt



class BasePage(QWidget):

    """
    Shared parent class for all application pages.

    Handles:
    - title placement
    - responsive layout
    - content sizing
    """


    def __init__(
        self,
        title="",
        parent=None
    ):

        super().__init__(parent)


        self.title_text = title


        self.setup_base_ui()



    # =====================================================
    # Base UI
    # =====================================================


    def setup_base_ui(self):


        self.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Expanding

        )


        self.main_layout = QVBoxLayout(
            self
        )


        self.main_layout.setContentsMargins(

            12,
            12,
            12,
            12

        )


        self.main_layout.setSpacing(
            10
        )



        #
        # Centered page title
        #

        if self.title_text:


            self.title_label = QLabel(
                self.title_text
            )


            self.title_label.setObjectName(
                "pageTitle"
            )


            self.title_label.setAlignment(
                Qt.AlignCenter
            )


            self.title_label.setSizePolicy(

                QSizePolicy.Expanding,

                QSizePolicy.Fixed

            )


            self.main_layout.addWidget(
                self.title_label
            )



        #
        # Content container
        #

        self.content_frame = QFrame()


        self.content_frame.setObjectName(
            "pageContent"
        )


        self.content_frame.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Expanding

        )


        self.content_layout = QVBoxLayout(
            self.content_frame
        )


        self.content_layout.setContentsMargins(

            8,
            8,
            8,
            8

        )


        self.content_layout.setSpacing(
            10
        )



        self.main_layout.addWidget(
            self.content_frame
        )



    # =====================================================
    # Widget Helpers
    # =====================================================


    def add_widget(
        self,
        widget
    ):

        """
        Add widgets into the page content area.
        """


        widget.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Preferred

        )


        self.content_layout.addWidget(
            widget
        )



    def add_layout(
        self,
        layout
    ):

        """
        Add custom layouts.
        """


        self.content_layout.addLayout(
            layout
        )



    def add_stretch(
        self
    ):

        """
        Push content upward.
        """


        self.content_layout.addStretch()



    # =====================================================
    # Status Helper
    # =====================================================


    def set_status(
        self,
        message
    ):

        """
        Update optional status label.
        """


        if hasattr(
            self,
            "status"
        ):


            self.status.setText(
                str(message)
            )



    # =====================================================
    # Resize Safety
    # =====================================================


    def resizeEvent(
        self,
        event
    ):


        self.setMinimumWidth(
            0
        )


        self.setMinimumHeight(
            0
        )


        super().resizeEvent(
            event
        )
