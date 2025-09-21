# ui/settings_tab.py

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QFormLayout, QLineEdit, QPushButton, QMessageBox, QHBoxLayout
)
from PyQt5.QtCore import Qt

class SettingsTab(QWidget):
    def __init__(self, parent=None, calibration_manager=None):
        """
        calibration_manager: object handling calibration parameters and thresholds
        """
        super().__init__(parent)
        self.calibration_manager = calibration_manager
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(15)

        title = QLabel("Calibration & Threshold Settings")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        form_layout = QFormLayout()
        form_layout.setLabelAlignment(Qt.AlignRight)
        form_layout.setFormAlignment(Qt.AlignCenter)

        # Example parameters
        self.inputs = {}
        parameters = [
            ("Temperature (°C)", "temp"),
            ("O₃ (ppb)", "o3"),
            ("CH₄ (ppm)", "ch4"),
            ("PM2.5 (µg/m³)", "pm25"),
            ("UV Index", "uv")
        ]

        for label_text, key in parameters:
            offset_input = QLineEdit()
            offset_input.setPlaceholderText("Offset (a)")
            gain_input   = QLineEdit()
            gain_input.setPlaceholderText("Gain (b)")
            self.inputs[f"{key}_offset"] = offset_input
            self.inputs[f"{key}_gain"]   = gain_input

            hbox = QHBoxLayout()
            hbox.addWidget(offset_input)
            hbox.addWidget(gain_input)
            form_layout.addRow(label_text, hbox)

        layout.addLayout(form_layout)

        # Threshold editing
        thresh_btn = QPushButton("Update Thresholds")
        thresh_btn.clicked.connect(self._save_settings)
        layout.addWidget(thresh_btn, alignment=Qt.AlignCenter)

        layout.addStretch(1)
        self.setLayout(layout)

    def _save_settings(self):
        # Collect calibration and threshold values
        settings = {}
        try:
            for key, widget in self.inputs.items():
                text = widget.text().strip()
                if not text:
                    continue
                # Convert to float
                settings[key] = float(text)
            # Pass to calibration manager
            if self.calibration_manager:
                self.calibration_manager.update_settings(settings)
            QMessageBox.information(self, "Saved", "Calibration and thresholds updated.")
        except ValueError:
            QMessageBox.warning(self, "Invalid Input", "Please enter valid numeric values.")
