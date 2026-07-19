"""
ui/pool_setup.py

XMRigStudio Production Pool Setup Page.

Features:
- Suggested mining pools
- Custom pool support
- Wallet configuration
- Worker configuration
- TLS option
- Donate percentage
- Generates XMRig config.json
- Loads existing configuration
- Applies miner settings
- Restarts miner

Date: 7-15-2026
"""

from __future__ import annotations


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QFormLayout,
    QGroupBox,
    QLabel,
    QComboBox,
    QLineEdit,
    QPushButton,
    QMessageBox,
    QSpinBox,
    QCheckBox,
    QSizePolicy,
    QHBoxLayout,
)

from PySide6.QtCore import Qt


from core.pool_manager import PoolManager
from core.config_generator import ConfigGenerator



class PoolSetupPage(QWidget):


    def __init__(
        self,
        updater=None,
        miner=None,
        parent=None
    ):

        super().__init__(parent)


        self.updater = updater
        self.miner = miner


        self.pool_manager = PoolManager()
        self.generator = ConfigGenerator()


        self.setup_ui()


        try:
            self.load_pools()

        except Exception as exc:

            self.status.setText(
                f"Pool loading error: {exc}"
            )


        try:
            self.load_existing_config()

        except Exception as exc:

            self.status.setText(
                f"Config load warning: {exc}"
            )



    # =====================================================
    # UI
    # =====================================================


    def setup_ui(self):


        layout = QVBoxLayout()


        layout.setContentsMargins(
            20,
            20,
            20,
            20
        )


        layout.setSpacing(
            12
        )



        title = QLabel(
            "Mining Pool Setup"
        )

        title.setObjectName(
            "title"
        )

        title.setAlignment(
            Qt.AlignCenter
        )


        layout.addWidget(
            title
        )



        # Pool section

        pool_box = QGroupBox(
            "Pool Configuration"
        )


        pool_form = QFormLayout()



        self.pool_combo = QComboBox()

        self.pool_combo.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Fixed
        )


        self.port_combo = QComboBox()


        self.custom_pool = QLineEdit()

        self.custom_pool.setPlaceholderText(
            "custom.pool.com"
        )


        self.custom_port = QLineEdit()

        self.custom_port.setPlaceholderText(
            "3333"
        )


        self.tls_check = QCheckBox(
            "Enable TLS"
        )


        self.save_pool_button = QPushButton(
            "Save Custom Pool"
        )


        pool_form.addRow(
            "Pool:",
            self.pool_combo
        )


        pool_form.addRow(
            "Port:",
            self.port_combo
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
            "",
            self.save_pool_button
        )


        pool_form.addRow(
            "TLS:",
            self.tls_check
        )


        pool_box.setLayout(
            pool_form
        )


        layout.addWidget(
            pool_box
        )



        # Identity

        identity_box = QGroupBox(
            "Mining Identity"
        )


        identity_form = QFormLayout()


        self.wallet_input = QLineEdit()


        self.worker_input = QLineEdit()


        self.donate_spin = QSpinBox()


        self.donate_spin.setRange(
            0,
            100
        )


        self.donate_spin.setValue(
            1
        )


        identity_form.addRow(
            "Wallet:",
            self.wallet_input
        )


        identity_form.addRow(
            "Worker:",
            self.worker_input
        )


        identity_form.addRow(
            "Donate %:",
            self.donate_spin
        )


        identity_box.setLayout(
            identity_form
        )


        layout.addWidget(
            identity_box
        )



        # Buttons

        buttons = QHBoxLayout()


        self.generate_button = QPushButton(
            "Generate Config"
        )


        self.apply_button = QPushButton(
            "Apply & Restart Miner"
        )


        self.generate_button.setFixedWidth(
            180
        )


        self.apply_button.setFixedWidth(
            180
        )


        buttons.addStretch()


        buttons.addWidget(
            self.generate_button
        )


        buttons.addWidget(
            self.apply_button
        )


        buttons.addStretch()


        layout.addLayout(
            buttons
        )



        self.status = QLabel(
            "Pool Setup Ready"
        )


        self.status.setAlignment(
            Qt.AlignCenter
        )


        layout.addWidget(
            self.status
        )


        layout.addStretch()


        self.setLayout(
            layout
        )



        # Signals

        self.pool_combo.currentTextChanged.connect(
            self.pool_changed
        )


        self.port_combo.currentTextChanged.connect(
            self.update_tls
        )


        self.generate_button.clicked.connect(
            self.generate_config
        )


        self.apply_button.clicked.connect(
            self.restart_miner
        )


        self.save_pool_button.clicked.connect(
            self.save_custom_pool
        )



    # =====================================================
    # Existing Config
    # =====================================================


    def load_existing_config(self):


        config = self.generator.load()


        if not config:

            self.wallet_input.setText(
                self.generator.DEFAULT_WALLET
            )


            self.worker_input.setText(
                self.generator.DEFAULT_WORKER
            )

            return



        pool = config.get(
            "pools",
            [{}]
        )[0]


        self.wallet_input.setText(

            pool.get(
                "user",
                self.generator.DEFAULT_WALLET
            )

        )


        self.worker_input.setText(

            pool.get(
                "rig-id",
                self.generator.DEFAULT_WORKER
            )

        )


        self.tls_check.setChecked(

            pool.get(
                "tls",
                False
            )

        )



    # =====================================================
    # Pools
    # =====================================================


    def load_pools(self):


        self.pool_combo.clear()


        self.pool_combo.addItem(
            "Custom"
        )


        pools = self.pool_manager.names()


        for pool in pools:

            self.pool_combo.addItem(
                pool
            )


        self.pool_changed(
            "Custom"
        )



    def pool_changed(
        self,
        name
    ):


        custom = (
            name == "Custom"
        )


        self.custom_pool.setEnabled(
            custom
        )


        self.custom_port.setEnabled(
            custom
        )


        self.port_combo.clear()


        if custom:

            return



        for port in self.pool_manager.ports(name):

            self.port_combo.addItem(
                str(port)
            )


        self.update_tls()



    def update_tls(self):


        name = self.pool_combo.currentText()


        if name != "Custom":

            self.tls_check.setChecked(

                self.pool_manager.tls(
                    name
                )

            )



    # =====================================================
    # Save Custom Pool
    # =====================================================


    def save_custom_pool(self):


        try:

            host = self.custom_pool.text().strip()

            port = self.custom_port.text().strip()


            if not host or not port:

                raise Exception(
                    "Enter custom pool and port"
                )


            self.pool_manager.add_pool(

                host,

                host,

                [
                    int(port)
                ],

                self.tls_check.isChecked()

            )


            self.load_pools()


            self.pool_combo.setCurrentText(
                host
            )


            self.status.setText(
                "Custom pool saved"
            )


        except Exception as exc:

            QMessageBox.warning(
                self,
                "Pool Error",
                str(exc)
            )



    # =====================================================
    # Config
    # =====================================================


    def get_pool_address(self):


        name = self.pool_combo.currentText()


        if name == "Custom":


            host = self.custom_pool.text().strip()

            port = self.custom_port.text().strip()


            if not host or not port:

                raise Exception(
                    "Custom pool missing"
                )


            return f"{host}:{port}"



        data = self.pool_manager.get(
            name
        )


        ports = self.pool_manager.ports(
            name
        )


        return (
            f"{data['url']}:{ports[0]}"
        )



    def generate_config(self):


        try:

            self.generator.generate(

                wallet=self.wallet_input.text().strip(),

                pool=self.get_pool_address(),

                worker=self.worker_input.text().strip(),

                tls=self.tls_check.isChecked(),

                donate=self.donate_spin.value()

            )


            self.status.setText(
                "config.json generated successfully"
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


            else:

                self.status.setText(
                    "Config saved"
                )



        except Exception as exc:


            QMessageBox.warning(
                self,
                "Restart Error",
                str(exc)
            )
