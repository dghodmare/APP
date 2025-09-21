# main.py
import sys, os
from PyQt5.QtCore import Qt, QCoreApplication
from PyQt5.QtWidgets import QApplication
from dashboard import Dashboard

def load_stylesheet(path: str) -> str:
    try:
        # open with utf-8 to avoid UnicodeDecodeError
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return ""

def main():
    # <-- Set the attribute before instantiating the app
    QCoreApplication.setAttribute(Qt.AA_EnableHighDpiScaling)

    app = QApplication(sys.argv)

    # Apply dark theme
    qss_path = os.path.join(os.getcwd(), "resources", "dark_style.qss")
    style = load_stylesheet(qss_path)
    if style:
        app.setStyleSheet(style)

    window = Dashboard()
    window.showMaximized()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
