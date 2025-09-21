# ui/charts_tab.py

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QSizePolicy
from PyQt5.QtCore import QTimer, Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import mplcursors
import random

class ChartsTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_ui()
        self._init_chart()
        self._start_timer()

    def _init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(15)

        title = QLabel("Real-Time Sensor Trends")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        self.canvas = FigureCanvas(Figure(figsize=(5, 3)))
        self.canvas.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        layout.addWidget(self.canvas)

        self.setLayout(layout)

    def _init_chart(self):
        self.ax = self.canvas.figure.subplots()
        self.ax.set_title("Parameter vs. Time")
        self.ax.set_xlabel("Time (s)")
        self.ax.set_ylabel("Value")

        # Define which parameters to plot
        self.lines = {
            'temperature': self.ax.plot([], [], label='Temperature (°C)', lw=2)[0],
            'pm2_5':       self.ax.plot([], [], label='PM2.5 (µg/m³)', lw=2)[0],
            # add more if desired...
        }

        self.ax.legend(loc='upper right')
        self.data = {k: [] for k in self.lines}
        self.time = []

        mplcursors.cursor(self.canvas.figure, hover=True)

    def _start_timer(self):
        self.timer = QTimer(self)
        self.timer.timeout.connect(self._update_chart)
        self.timer.start(1000)

    def _update_chart(self):
        # This placeholder randomizer can be left or removed if real data flows via append_data
        t = len(self.time) + 1
        self.time.append(t)
        for key, line in self.lines.items():
            self.data[key].append(random.uniform(0, 100))
            line.set_data(self.time, self.data[key])
        self.ax.relim()
        self.ax.autoscale_view()
        self.canvas.draw_idle()

    def append_data(self, reading: dict):
        """
        Called from Dashboard.handle_new_reading to push new points.
        """
        t = len(self.time) + 1
        self.time.append(t)
        for key, line in self.lines.items():
            if key in reading:
                self.data[key].append(reading[key])
                line.set_data(self.time, self.data[key])
        self.ax.relim()
        self.ax.autoscale_view()
        self.canvas.draw_idle()
