# ui/export_tab.py

import os
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QPushButton, QFileDialog, QMessageBox
)
from PyQt5.QtCore import Qt
import pandas as pd
from fpdf import FPDF

class ExportTab(QWidget):
    def __init__(self, parent=None, data_manager=None):
        """
        data_manager: your data handling object that provides session data as a DataFrame
        """
        super().__init__(parent)
        self.data_manager = data_manager
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(20)

        title = QLabel("Export Session Data")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(title)

        # CSV export button
        self.csv_btn = QPushButton("Export to CSV")
        self.csv_btn.clicked.connect(self.export_to_csv)
        layout.addWidget(self.csv_btn)

        # PDF export button
        self.pdf_btn = QPushButton("Export to PDF")
        self.pdf_btn.clicked.connect(self.export_to_pdf)
        layout.addWidget(self.pdf_btn)

        layout.addStretch(1)
        self.setLayout(layout)

    def export_to_csv(self):
        df = self.data_manager.get_current_session_df()
        if df is None or df.empty:
            QMessageBox.warning(self, "No Data", "No session data to export.")
            return

        path, _ = QFileDialog.getSaveFileName(
            self, "Save CSV", os.getcwd(), "CSV Files (*.csv)"
        )
        if not path:
            return

        try:
            df.to_csv(path, index=False)
            QMessageBox.information(self, "Success", f"CSV saved to:\n{path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save CSV:\n{e}")

    def export_to_pdf(self):
        df = self.data_manager.get_current_session_df()
        if df is None or df.empty:
            QMessageBox.warning(self, "No Data", "No session data to export.")
            return

        path, _ = QFileDialog.getSaveFileName(
            self, "Save PDF", os.getcwd(), "PDF Files (*.pdf)"
        )
        if not path:
            return

        try:
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            pdf.cell(0, 10, "Session Data Export", ln=True, align='C')
            pdf.ln(5)

            # Add table header
            col_width = pdf.w / (len(df.columns) + 1)
            row_height = pdf.font_size * 1.5
            for col in df.columns:
                pdf.cell(col_width, row_height, str(col), border=1)
            pdf.ln(row_height)

            # Add table rows
            for _, row in df.iterrows():
                for item in row:
                    pdf.cell(col_width, row_height, str(item), border=1)
                pdf.ln(row_height)

            pdf.output(path)
            QMessageBox.information(self, "Success", f"PDF saved to:\n{path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save PDF:\n{e}")
