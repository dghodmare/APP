# ui/live_tab.py

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QProgressBar, QSizePolicy
)
from PyQt5.QtCore import Qt

class LiveTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(15)

        # Title
        title = QLabel("Live Sensor Readings")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        # Gauges container
        gauges_layout = QHBoxLayout()
        gauges_layout.setSpacing(20)

        # Prepare a dict to hold parameter→gauge references
        self.gauges = {}

        for label_text, key in [
            ("Temperature (°C)", "temperature"),
            ("O₃ (ppb)",      "o3"),
            ("CH₄ (ppm)",     "ch4"),
            ("PM2.5 (µg/m³)", "pm2_5"),
            ("UV Index",      "uv_index"),
        ]:
            w = self._create_gauge_widget(label_text, key)
            gauges_layout.addWidget(w)

        layout.addLayout(gauges_layout)
        layout.addStretch(1)
        self.setLayout(layout)

    def _create_gauge_widget(self, label_text: str, key: str) -> QWidget:
        """Create gauge + label, store QProgressBar in self.gauges[key]."""
        widget = QWidget()
        vbox = QVBoxLayout()
        vbox.setAlignment(Qt.AlignCenter)

        label = QLabel(label_text)
        label.setAlignment(Qt.AlignCenter)
        label.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)

        gauge = QProgressBar()
        gauge.setOrientation(Qt.Vertical)
        gauge.setRange(0, 100)
        gauge.setValue(0)
        gauge.setTextVisible(True)
        gauge.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # Store for updates
        self.gauges[key] = gauge

        vbox.addWidget(label)
        vbox.addWidget(gauge)
        widget.setLayout(vbox)
        return widget

    def update_gauges(self, reading: dict):
        """
        Update each gauge with the latest reading.
        Expects reading keys matching self.gauges.
        """
        for param, gauge in self.gauges.items():
            if param in reading:
                # Normalize or map to gauge range if needed
                val = reading[param]
                try:
                    gauge.setValue(int(val))
                except Exception:
                    gauge.setValue(0)
