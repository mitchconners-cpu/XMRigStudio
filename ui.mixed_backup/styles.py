"""
ui/styles.py

XMRigStudio Production Dark Theme v6.

Provides:
- Main window styling
- Toolbar styling
- Responsive tabs
- Page titles
- Cards
- Panels
- Buttons
- Inputs
- Tables
- Scrollbars

Date:
7-17-2026
"""


APP_STYLE = """

/* =====================================================
   Global Application
===================================================== */


QMainWindow {

    background-color: #101010;

}



QWidget {

    background-color: #101010;

    color: #eeeeee;

    font-family: Arial;

    font-size: 13px;

}



/* =====================================================
   Toolbar
===================================================== */


QToolBar {

    background-color: #181818;

    border-bottom: 1px solid #3d3d3d;

    spacing: 6px;

    padding: 6px;

}



QToolButton {

    background-color: #303030;

    color: white;

    border: 1px solid #555555;

    border-radius: 5px;

    padding: 6px 12px;

}



QToolButton:hover {

    background-color: #00c853;

    color: black;

}



/* =====================================================
   Page Titles
===================================================== */


QLabel#title,
QLabel#pageTitle {

    background: transparent;

    color: white;

    font-size: 20px;

    font-weight: bold;

    padding: 8px;

}



/* =====================================================
   Page Content
===================================================== */


QFrame#pageContent {

    background-color: #101010;

}



QLabel {

    color: #eeeeee;

    background: transparent;

}



/* =====================================================
   Tabs
===================================================== */


QTabWidget {

    background-color: #101010;

}



QTabWidget::pane {

    background-color: #1b1b1b;

    border: 1px solid #3a3a3a;

    border-radius: 6px;

}



QTabBar {

    background-color: #101010;

}



QTabBar::tab {

    background-color: #303030;

    color: white;

    min-height: 32px;

    min-width: 90px;

    padding: 8px 14px;

    margin-right: 3px;

    border: 1px solid #555555;

    border-bottom: none;

    border-top-left-radius: 6px;

    border-top-right-radius: 6px;

}



QTabBar::tab:selected {

    background-color: #00c853;

    color: black;

    font-weight: bold;

}



QTabBar::tab:hover {

    background-color: #505050;

}



/* =====================================================
   Group Boxes
===================================================== */


QGroupBox {

    background-color: #1b1b1b;

    border: 1px solid #3d3d3d;

    border-radius: 8px;

    margin-top: 18px;

    padding: 12px;

    color: white;

    font-weight: bold;

}



QGroupBox::title {

    subcontrol-origin: margin;

    left: 12px;

    padding: 0px 6px;

    color: #00c853;

}



/* =====================================================
   Buttons
===================================================== */


QPushButton {

    background-color: #303030;

    color: white;

    border: 1px solid #555555;

    border-radius: 6px;

    padding: 8px 14px;

    min-height: 28px;

}



QPushButton:hover {

    background-color: #00c853;

    color: black;

}



QPushButton:pressed {

    background-color: #009624;

}



/* =====================================================
   Inputs
===================================================== */


QLineEdit,
QTextEdit,
QPlainTextEdit,
QComboBox,
QSpinBox {

    background-color: #1b1b1b;

    color: white;

    border: 1px solid #555555;

    border-radius: 5px;

    padding: 6px;

}



QComboBox QAbstractItemView {

    background-color: #1b1b1b;

    color: white;

    selection-background-color: #00c853;

    selection-color: black;

}



/* =====================================================
   Cards
===================================================== */


QFrame#statCard,
QFrame#poolCard {

    background-color: #1b1b1b;

    border: 1px solid #3d3d3d;

    border-radius: 8px;

}



QLabel#statTitle,
QLabel#poolTitle {

    color: #00c853;

    font-weight: bold;

}



QLabel#statValue {

    color: white;

    font-size: 16px;

    font-weight: bold;

}



/* =====================================================
   Charts
===================================================== */


QWidget#hashrateChart {

    background-color: #1b1b1b;

    border: 1px solid #3d3d3d;

    border-radius: 8px;

}



/* =====================================================
   Tables
===================================================== */


QTableWidget,
QTableView {

    background-color: #1b1b1b;

    color: white;

    gridline-color: #444444;

    border: 1px solid #3d3d3d;

}



QHeaderView::section {

    background-color: #303030;

    color: white;

    padding: 6px;

    border: 1px solid #555555;

}



/* =====================================================
   Logs
===================================================== */


QTextEdit#logViewer,
QPlainTextEdit#logViewer {

    background-color: #111111;

    color: #00ff88;

    font-family: monospace;

    font-size: 12px;

}



/* =====================================================
   Scrollbars
===================================================== */


QScrollBar:vertical {

    background-color: #101010;

    width: 12px;

}



QScrollBar::handle:vertical {

    background-color: #555555;

    border-radius: 6px;

}



QScrollBar::handle:vertical:hover {

    background-color: #00c853;

}



QScrollBar:horizontal {

    background-color: #101010;

    height: 12px;

}



QScrollBar::handle:horizontal {

    background-color: #555555;

    border-radius: 6px;

}



QScrollBar::handle:horizontal:hover {

    background-color: #00c853;

}

"""
