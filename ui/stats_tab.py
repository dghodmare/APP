# ui/stats_tab.py

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QPushButton
)
from PyQt5.QtCore import Qt

class StatsTab(QWidget):
    def __init__(self, parent=None, data_manager=None):
        """
        data_manager: object providing summary statistics
        """
        super().__init__(parent)
        self.data_manager = data_manager
        self._init_ui()
        self._load_stats()

    def _init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(15)

        title = QLabel("Statistical Summary")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        # Table for stats
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Parameter", "Min", "Max", "Mean", "Std Dev"])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

        # Trendline toggle (implementation in charts)
        self.trend_btn = QPushButton("Toggle Trendlines")
        self.trend_btn.clicked.connect(self._toggle_trendlines)
        layout.addWidget(self.trend_btn, alignment=Qt.AlignCenter)

        layout.addStretch(1)
        self.setLayout(layout)

    def _load_stats(self):
        stats = {}
        if self.data_manager:
            stats = self.data_manager.get_summary_stats()  
            # Expected format: { "Temperature": (min, max, mean, std), ... }

        self.table.setRowCount(len(stats))
        for row, (param, values) in enumerate(stats.items()):
            self.table.setItem(row, 0, QTableWidgetItem(param))
            for col, val in enumerate(values, start=1):
                self.table.setItem(row, col, QTableWidgetItem(f"{val:.2f}"))

    def _toggle_trendlines(self):
        # Signal or direct call to ChartsTab to toggle trendlines
        # e.g., self.parent().charts_tab.toggle_trendlines()
        pass
