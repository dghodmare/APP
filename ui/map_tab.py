# ui/map_tab.py

import os
import tempfile
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt5.QtCore import Qt, QUrl
from PyQt5.QtWebEngineWidgets import QWebEngineView
import folium
from folium.plugins import HeatMap

class MapTab(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_ui()
        self._create_map()

    def _init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(15)

        title = QLabel("Pollutant Heatmap")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        self.web_view = QWebEngineView()
        layout.addWidget(self.web_view, stretch=1)

        self.setLayout(layout)

    def _create_map(self, data=None):
        # Center on India by default
        m = folium.Map(location=[20.5937, 78.9629], zoom_start=5)

        # If data provided as list of [lat,lon,weight], add heatmap
        if data:
            HeatMap(data, radius=25, blur=15, max_zoom=6).add_to(m)

        # Save & load
        tmp = tempfile.NamedTemporaryFile(suffix=".html", delete=False)
        m.save(tmp.name)
        self.web_view.load(QUrl.fromLocalFile(tmp.name))
        self._tmp_file = tmp.name  # keep reference so it isn't GC’d

    def update_heatmap(self, df):
        """
        Regenerate heatmap from DataFrame.
        Expects df with 'latitude','longitude' and a numeric column to weight by,
        e.g., 'pm2_5'.
        """
        # Build [lat, lon, weight] list
        if {'latitude','longitude','pm2_5'}.issubset(df.columns):
            records = df[['latitude','longitude','pm2_5']].dropna().values.tolist()
        else:
            records = None

        # Re-create map with new data
        self._create_map(data=records)
