"""
ui/layouts.py

XMRigStudio UI layout helpers.

Standardizes:
- margins
- spacing
- expansion behavior

Date added: 7-15-2026
"""

from PySide6.QtWidgets import (
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
)



def configure_layout(
    layout,
    margins=20,
    spacing=12
):

    layout.setContentsMargins(
        margins,
        margins,
        margins,
        margins
    )


    layout.setSpacing(
        spacing
    )


    return layout



def vbox():

    return configure_layout(
        QVBoxLayout()
    )



def hbox():

    return configure_layout(
        QHBoxLayout()
    )



def grid():

    return configure_layout(
        QGridLayout()
    )
