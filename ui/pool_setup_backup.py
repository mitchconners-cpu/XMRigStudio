"""
ui/pool_setup.py

XMRigStudio Production Pool Setup Page.

Features:
- Mining pool selection
- Port selection
- Wallet configuration
- Worker configuration
- Donate percentage
- TLS option
- Generates XMRig config.json
- Restarts miner

Production Layout v2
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
)

from PySide6.QtCore import Qt

from core.pool_manager import PoolManager
from core.config_generator import ConfigGenerator


class PoolSetupPage(QWidget):

    def __init__(
        self,
        updater=None,
        miner=None,
        parent=None,
    ):

        super().__init__(parent)

        self.updater = updater
        self.miner = miner

        self.pool_manager = PoolManager()
        self.generator = ConfigGenerator()

        self.setup_ui()
        self.load_pools()

    # =====================================================
    # UI
    # =====================================================

    def setup_ui(self):

        layout = QVBoxLayout(self)

        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)

        title = QLabel("Mining Pool Setup")
        title.setAlignment(Qt.AlignCenter)
        title.setFixedHeight(34)

        layout.addWidget(title)

        # -------------------------------------------------

        box = QGroupBox("XMRig Pool Configuration")

        box.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Maximum,
        )

        form = QFormLayout()

        form.setContentsMargins(20, 20, 20, 20)
        form.setHorizontalSpacing(20)
        form.setVerticalSpacing(12)

        # -------------------------------------------------

        self.pool_combo = QComboBox()
        self.port_combo = QComboBox()

        self.wallet_input = QLineEdit()
        self.worker_input = QLineEdit()

        self.wallet_input.setText(
            self.generator.DEFAULT_WALLET
        )

        self.worker_input.setText(
            self.generator.DEFAULT_WORKER
        )

        self.donate_spin = QSpinBox()
        self.donate_spin.setRange(0, 100)
        self.donate_spin.setValue(1)

        self.tls_check = QCheckBox("Enable TLS")

        # -------------------------------------------------
        # Prevent giant controls
        # -------------------------------------------------

        controls = [

            self.pool_combo,
            self.port_combo,
            self.wallet_input,
            self.worker_input,
            self.donate_spin,

        ]

        for control in controls:

            control.setFixedHeight(34)

            control.setSizePolicy(
                QSizePolicy.Expanding,
                QSizePolicy.Fixed,
            )

        # -------------------------------------------------

        form.addRow("Pool:", self.pool_combo)
        form.addRow("Port:", self.port_combo)
        form.addRow("Wallet:", self.wallet_input)
        form.addRow("Worker:", self.worker_input)
        form.addRow("Donate %:", self.donate_spin)
        form.addRow("TLS:", self.tls_check)

        box.setLayout(form)

        layout.addWidget(box)

        # -------------------------------------------------
        # Buttons
        # -------------------------------------------------

        self.generate_button = QPushButton(
            "Generate Config"
        )

        self.apply_button = QPushButton(
            "Apply && Restart Miner"
        )

        for button in (
            self.generate_button,
            self.apply_button,
        ):

            button.setFixedHeight(38)

            button.setSizePolicy(
                QSizePolicy.Expanding,
                QSizePolicy.Fixed,
            )

            layout.addWidget(button)

        # -------------------------------------------------

        self.status = QLabel("Ready")

        self.status.setAlignment(
            Qt.AlignCenter
        )

        self.status.setMinimumHeight(28)

        layout.addWidget(self.status)

        # Push everything to the top

        layout.addStretch()

        # -------------------------------------------------
        # Signals
        # -------------------------------------------------

        self.pool_combo.currentTextChanged.connect(
            self.update_ports
        )

        self.generate_button.clicked.connect(
            self.generate_config
        )

        self.apply_button.clicked.connect(
            self.restart_miner
        )

    # =====================================================
    # Pools
    # =====================================================

    def load_pools(self):

        self.pool_combo.clear()

        for pool in self.pool_manager.names():
            self.pool_combo.addItem(pool)

        self.update_ports()

    def update_ports(self):

        self.port_combo.clear()

        pool = self.pool_combo.currentText()

        if not pool:
            return

        for port in self.pool_manager.ports(pool):
            self.port_combo.addItem(str(port))

    # =====================================================
    # Generate Config
    # =====================================================

    def generate_config(self):

        try:

            pool_name = self.pool_combo.currentText()
            port = self.port_combo.currentText()

            if not pool_name:
                raise Exception("No mining pool selected")

            if not port:
                raise Exception("No pool port selected")

            pool_data = self.pool_manager.get(pool_name)

            full_pool = f"{pool_data['url']}:{port}"

            wallet = self.wallet_input.text().strip()
            worker = self.worker_input.text().strip()

            if not wallet:
                wallet = self.generator.DEFAULT_WALLET

            if not worker:
                worker = self.generator.DEFAULT_WORKER

            self.generator.generate(
                wallet=wallet,
                pool=full_pool,
                worker=worker,
                tls=self.tls_check.isChecked(),
                donate=self.donate_spin.value(),
            )

            self.status.setText(
                f"Config created: {full_pool}"
            )

        except Exception as exc:

            QMessageBox.critical(
                self,
                "Generation Failed",
                str(exc),
            )

    # =====================================================
    # Restart Miner
    # =====================================================

    def restart_miner(self):

        try:

            self.generate_config()

            if not self.miner:

                self.status.setText(
                    "Config generated. Miner controller unavailable."
                )

                return

            result = self.miner.restart()

            if isinstance(result, dict):

                self.status.setText(
                    result.get(
                        "message",
                        "Miner restarted",
                    )
                )

            else:

                self.status.setText(
                    "Miner restart requested"
                )

        except Exception as exc:

            QMessageBox.warning(
                self,
                "Restart Error",
                str(exc),
            )
