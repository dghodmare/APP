# sensors.py

import threading
import time
import random
import json

# If you intend to use serial:
try:
    import serial
except ImportError:
    serial = None

# If you intend to use HTTP requests:
try:
    import requests
except ImportError:
    requests = None


class CalibrationManager:
    """
    Stores calibration settings (offset and gain) for each sensor parameter.
    Calibration formula: calibrated = raw * gain + offset
    """
    def __init__(self):
        # default: no calibration (gain=1, offset=0)
        self.settings = {
            "temperature": {"gain": 1.0, "offset": 0.0},
            "humidity":    {"gain": 1.0, "offset": 0.0},
            "pressure":    {"gain": 1.0, "offset": 0.0},
            "o3":          {"gain": 1.0, "offset": 0.0},
            "ch4":         {"gain": 1.0, "offset": 0.0},
            "pm1_0":       {"gain": 1.0, "offset": 0.0},
            "pm2_5":       {"gain": 1.0, "offset": 0.0},
            "pm10":        {"gain": 1.0, "offset": 0.0},
            "uv_index":    {"gain": 1.0, "offset": 0.0},
        }

    def update_settings(self, settings: dict):
        """
        Update calibration settings.
        'settings' keys should be '<param>_gain' or '<param>_offset'.
        """
        for key, val in settings.items():
            param, typ = key.rsplit("_", 1)
            if param in self.settings and typ in ("gain", "offset"):
                self.settings[param][typ] = val

    def calibrate(self, param: str, raw_value: float) -> float:
        """
        Apply calibration to a raw sensor value.
        """
        cfg = self.settings.get(param, {"gain": 1.0, "offset": 0.0})
        return raw_value * cfg["gain"] + cfg["offset"]


class SensorReader:
    """
    Handles live or simulated sensor data feed.
    Calls `data_callback` with each calibrated reading.
    """
    def __init__(
        self,
        data_callback,
        calibration_manager: CalibrationManager,
        mode: str = "simulate",
        serial_port: str = "/dev/ttyUSB0",
        baudrate: int = 9600,
        http_endpoint: str = None,
        interval: float = 1.0
    ):
        """
        :param data_callback: function(reading_dict) to call on each new reading
        :param calibration_manager: instance of CalibrationManager
        :param mode: "simulate", "serial", or "http"
        :param serial_port: COM port or device path for serial mode
        :param baudrate: serial baud rate
        :param http_endpoint: URL for HTTP GET mode
        :param interval: time between readings, in seconds
        """
        self.callback = data_callback
        self.calib = calibration_manager
        self.mode = mode
        self.interval = interval
        self.serial_port = serial_port
        self.baudrate = baudrate
        self.http_endpoint = http_endpoint
        self._stop_event = threading.Event()
        self.thread = threading.Thread(target=self._run, daemon=True)

        # Initialize serial if requested
        if self.mode == "serial" and serial:
            self.ser = serial.Serial(self.serial_port, self.baudrate, timeout=1)
        else:
            self.ser = None

        # Validate HTTP mode
        if self.mode == "http" and not requests:
            raise ImportError("requests library required for HTTP mode")

    def start(self):
        """Begin the background thread of readings."""
        self._stop_event.clear()
        if not self.thread.is_alive():
            self.thread.start()

    def stop(self):
        """Signal the thread to stop and wait for it."""
        self._stop_event.set()
        if self.thread.is_alive():
            self.thread.join()

    def _run(self):
        while not self._stop_event.is_set():
            raw = self._get_raw_reading()
            if raw:
                # Apply calibration to each value
                calibrated = {
                    param: self.calib.calibrate(param, raw_val)
                    for param, raw_val in raw.items()
                }
                # Invoke callback with calibrated values
                self.callback(calibrated)
            time.sleep(self.interval)

    def _get_raw_reading(self) -> dict:
        if self.mode == "simulate":
            # Simulated sensor outputs
            return {
                "temperature": random.uniform(20, 35),
                "humidity":    random.uniform(30, 70),
                "pressure":    random.uniform(950, 1050),
                "o3":          random.uniform(10, 80),
                "ch4":         random.uniform(0.5, 5),
                "pm1_0":       random.uniform(5, 50),
                "pm2_5":       random.uniform(10, 100),
                "pm10":        random.uniform(20, 150),
                "uv_index":    random.uniform(0, 11),
            }

        elif self.mode == "serial" and self.ser:
            try:
                line = self.ser.readline().decode().strip()
                # Expect a JSON string from ESP32
                data = json.loads(line)
                return data
            except Exception:
                return {}

        elif self.mode == "http" and self.http_endpoint:
            try:
                response = requests.get(self.http_endpoint, timeout=2)
                return response.json()
            except Exception:
                return {}

        else:
            return {}
