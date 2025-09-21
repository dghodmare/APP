# dashboard.py

import sys
import os
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QTabWidget, QVBoxLayout
from PyQt5.QtCore import Qt

# Tab modules
from ui.live_tab     import LiveTab
from ui.charts_tab   import ChartsTab
from ui.map_tab      import MapTab
from ui.export_tab   import ExportTab
from ui.settings_tab import SettingsTab
from ui.stats_tab    import StatsTab

# Core managers
from data_manager import DataManager
from sensors      import CalibrationManager

class Dashboard(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HAQM Dashboard")
        self.setMinimumSize(800, 600)

        # Initialize core data & calibration managers
        self.data_manager        = DataManager(auto_save_folder=os.path.join(os.getcwd(), "sessions"))
        self.calibration_manager = CalibrationManager()

        self._init_ui()

    def _init_ui(self):
        # Central widget and layout
        central_widget = QWidget()
        central_layout = QVBoxLayout()
        central_widget.setLayout(central_layout)
        self.setCentralWidget(central_widget)

        # Tab widget
        self.tabs = QTabWidget()
        self.tabs.setTabPosition(QTabWidget.North)
        self.tabs.setMovable(False)

        # Instantiate each tab with its dependencies
        self.live_tab     = LiveTab(parent=self)
        self.charts_tab   = ChartsTab(parent=self)
        self.map_tab      = MapTab(parent=self)
        self.export_tab   = ExportTab(parent=self, data_manager=self.data_manager)
        self.settings_tab = SettingsTab(parent=self, calibration_manager=self.calibration_manager)
        self.stats_tab    = StatsTab(parent=self, data_manager=self.data_manager)

        # Add tabs
        self.tabs.addTab(self.live_tab,     "Live")
        self.tabs.addTab(self.charts_tab,   "Charts")
        self.tabs.addTab(self.map_tab,      "Map")
        self.tabs.addTab(self.export_tab,   "Export")
        self.tabs.addTab(self.settings_tab, "Settings")
        self.tabs.addTab(self.stats_tab,    "Stats")

        # Add tab widget to layout
        central_layout.addWidget(self.tabs)
        central_layout.setStretchFactor(self.tabs, 1)

        # Optional: connect tab-change signal if needed
        # self.tabs.currentChanged.connect(self.on_tab_changed)

    # def on_tab_changed(self, index):
    #     print(f"Switched to tab: {self.tabs.tabText(index)}")

def load_stylesheet(path: str) -> str:
    """Load QSS stylesheet from file."""
    try:
        with open(path, 'r') as f:
            return f.read()
    except FileNotFoundError:
        return ""

def main():
    app = QApplication(sys.argv)
    app.setAttribute(Qt.AA_EnableHighDpiScaling)

    # Apply dark theme
    qss = load_stylesheet(os.path.join(os.getcwd(), "resources", "dark_style.qss"))
    if qss:
        app.setStyleSheet(qss)

    window = Dashboard()
    window.showMaximized()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
