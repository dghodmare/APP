# data_manager.py

import os
import pandas as pd
from datetime import datetime

class DataManager:
    def __init__(self, auto_save_folder: str = "sessions"):
        """
        Manages sensor data storage, session folders, and summary stats.
        """
        self.auto_save_folder = auto_save_folder
        os.makedirs(self.auto_save_folder, exist_ok=True)

        self.current_session = None  # pandas.DataFrame
        self.session_start = None

    def start_session(self):
        """
        Initialize a new session DataFrame and timestamp.
        """
        self.session_start = datetime.now()
        cols = [
            "timestamp",
            "temperature",
            "humidity",
            "pressure",
            "o3",
            "ch4",
            "pm1_0",
            "pm2_5",
            "pm10",
            "uv_index"
        ]
        self.current_session = pd.DataFrame(columns=cols)

    def add_reading(self, reading: dict):
        """
        Append a new reading to current_session.
        `reading` dict keys must match DataFrame columns (except timestamp).
        """
        if self.current_session is None:
            self.start_session()

        row = {
            "timestamp": datetime.now(),
            **reading
        }
        self.current_session = self.current_session.append(row, ignore_index=True)

    def get_current_session_df(self) -> pd.DataFrame:
        """
        Returns the current session DataFrame.
        """
        return self.current_session.copy() if self.current_session is not None else pd.DataFrame()

    def save_current_session(self):
        """
        Auto-save the current session to a timestamped CSV.
        """
        if self.current_session is None or self.current_session.empty:
            return None

        ts_str = self.session_start.strftime("%Y%m%d_%H%M%S")
        filename = f"session_{ts_str}.csv"
        path = os.path.join(self.auto_save_folder, filename)
        self.current_session.to_csv(path, index=False)
        return path

    def get_summary_stats(self) -> dict:
        """
        Compute min, max, mean, std for each numeric column.
        Returns dict: { parameter: (min, max, mean, std) }
        """
        if self.current_session is None or self.current_session.empty:
            return {}

        df = self.current_session.select_dtypes(include="number")
        stats = {}
        for col in df.columns:
            stats[col] = (
                df[col].min(),
                df[col].max(),
                df[col].mean(),
                df[col].std()
            )
        return stats
