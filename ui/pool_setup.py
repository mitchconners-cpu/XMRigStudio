"""
ui/pool_setup.py

XMRigStudio Production Pool Setup v3.

Features:
- Load current miner config
- Configure pool
- Configure wallet
- Configure worker
- TLS support
- Generate XMRig config
- Restart miner
- Responsive layout
- Prevents tab overflow

Architecture:
- Uses BasePage foundation
- Compatible with MainWindow sizing rules

Date:
7-17-2026
"""


from __future__ import annotations


import json

from pathlib import Path


from PySide6.QtWidgets import (
    QGroupBox,
    QFormLayout,
    QLabel,
    QComboBox,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QSpinBox,
    QCheckBox,
    QHBoxLayout,
    QSizePolicy,
)


from PySide6.QtCore import Qt


from core.pool_manager import PoolManager
from core.config_generator import ConfigGenerator
from core.config import AppConfig


from ui.base_page import BasePage



class PoolSetupPage(BasePage):


    def __init__(
        self,
        updater=None,
        miner=None,
        parent=None
    ):

        super().__init__(
            "Mining Pool Setup",
            parent
        )


        self.updater = updater

        self.miner = miner


        self.pool_manager = PoolManager()

        self.generator = ConfigGenerator()

        self.config = AppConfig()


        self.setup_ui()


        self.load_pools()

        self.load_existing_config()



    # =====================================================
    # UI
    # =====================================================


    def setup_ui(self):


        #
        # Pool section
        #

        pool_box = QGroupBox(
            "Pool Configuration"
        )


        pool_box.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Fixed

        )


        pool_form = QFormLayout()


        pool_form.setFieldGrowthPolicy(

            QFormLayout.AllNonFixedFieldsGrow

        )



        self.pool_combo = QComboBox()

        self.custom_pool = QLineEdit()

        self.custom_port = QLineEdit()

        self.tls = QCheckBox(
            "TLS Enabled"
        )



        self.custom_pool.setPlaceholderText(
            "pool.example.com"
        )


        self.custom_port.setPlaceholderText(
            "Port"
        )



        pool_form.addRow(
            "Pool:",
            self.pool_combo
        )


        pool_form.addRow(
            "Custom Host:",
            self.custom_pool
        )


        pool_form.addRow(
            "Custom Port:",
            self.custom_port
        )


        pool_form.addRow(
            "TLS:",
            self.tls
        )


        pool_box.setLayout(
            pool_form
        )


        self.add_widget(
            pool_box
        )



        #
        # Identity section
        #

        identity_box = QGroupBox(
            "Mining Identity"
        )


        identity_box.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Fixed

        )


        identity_form = QFormLayout()


        identity_form.setFieldGrowthPolicy(

            QFormLayout.AllNonFixedFieldsGrow

        )



        self.wallet = QLineEdit()

        self.worker = QLineEdit()



        self.donate = QSpinBox()


        self.donate.setRange(
            0,
            100
        )


        self.donate.setValue(
            1
        )



        identity_form.addRow(
            "Wallet:",
            self.wallet
        )


        identity_form.addRow(
            "Worker:",
            self.worker
        )


        identity_form.addRow(
            "Donate:",
            self.donate
        )



        identity_box.setLayout(
            identity_form
        )


        self.add_widget(
            identity_box
        )



        #
        # Buttons
        #

        buttons = QHBoxLayout()


        self.generate = QPushButton(
            "Generate Config"
        )


        self.restart = QPushButton(
            "Apply & Restart Miner"
        )


        self.generate.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Fixed

        )


        self.restart.setSizePolicy(

            QSizePolicy.Expanding,

            QSizePolicy.Fixed

        )



        buttons.addWidget(
            self.generate
        )


        buttons.addWidget(
            self.restart
        )


        self.main_layout.addLayout(
            buttons
        )



        self.status = QLabel(
            "Ready"
        )


        self.status.setAlignment(
            Qt.AlignCenter
        )


        self.status.setWordWrap(
            True
        )


        self.main_layout.addWidget(
            self.status
        )



        self.add_stretch()



        #
        # Events
        #

        self.generate.clicked.connect(
            self.generate_config
        )


        self.restart.clicked.connect(
            self.restart_miner
        )


        self.pool_combo.currentTextChanged.connect(
            self.pool_changed
        )



    # =====================================================
    # Pool Loading
    # =====================================================


    def load_pools(self):


        self.pool_combo.clear()


        self.pool_combo.addItem(
            "Custom"
        )


        try:


            for name in self.pool_manager.names():

                self.pool_combo.addItem(
                    name
                )


        except Exception:


            pass



    # =====================================================
    # Existing Config
    # =====================================================


    def load_existing_config(self):


        try:


            path = Path(
                self.config.miner_config_path()
            )


            if not path.exists():


                self.wallet.setText(
                    self.generator.DEFAULT_WALLET
                )


                self.worker.setText(
                    self.generator.DEFAULT_WORKER
                )


                return



            with open(

                path,

                "r",

                encoding="utf-8"

            ) as file:


                data = json.load(
                    file
                )



            pool = data.get(
                "pools",
                [{}]
            )[0]



            self.wallet.setText(

                pool.get(
                    "user",
                    self.generator.DEFAULT_WALLET
                )

            )



            self.worker.setText(

                pool.get(
                    "rig-id",
                    self.generator.DEFAULT_WORKER
                )

            )



            self.tls.setChecked(

                bool(
                    pool.get(
                        "tls",
                        False
                    )
                )

            )



            self.status.setText(
                "Loaded current config"
            )



        except Exception as exc:


            self.status.setText(
                str(exc)
            )



    # =====================================================
    # Pool Selection
    # =====================================================


    def pool_changed(
        self,
        name
    ):


        if name == "Custom":

            return



        try:


            data = self.pool_manager.get(
                name
            )


            self.custom_pool.setText(

                data.get(
                    "url",
                    ""
                )

            )


            ports = self.pool_manager.ports(
                name
            )


            if ports:

                self.custom_port.setText(

                    str(
                        ports[0]
                    )

                )



            self.tls.setChecked(

                self.pool_manager.tls(
                    name
                )

            )


        except Exception as exc:


            self.status.setText(
                str(exc)
            )



    # =====================================================
    # Config Generation
    # =====================================================


    def get_pool(self):


        host = self.custom_pool.text().strip()

        port = self.custom_port.text().strip()



        if not host or not port:

            raise Exception(
                "Pool address missing"
            )



        return (
            f"{host}:{port}"
        )



    def generate_config(self):


        try:


            self.generator.generate(

                wallet=self.wallet.text().strip(),

                pool=self.get_pool(),

                worker=self.worker.text().strip(),

                tls=self.tls.isChecked(),

                donate=self.donate.value()

            )



            self.status.setText(
                "Config generated"
            )



        except Exception as exc:


            QMessageBox.critical(

                self,

                "Config Error",

                str(exc)

            )



    # =====================================================
    # Restart
    # =====================================================


    def restart_miner(self):


        try:


            self.generate_config()



            if self.miner:


                self.miner.restart()


                self.status.setText(
                    "Miner restart requested"
                )



        except Exception as exc:


            QMessageBox.warning(

                self,

                "Restart Error",

                str(exc)

            )
