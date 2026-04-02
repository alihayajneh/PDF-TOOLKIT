from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFileDialog, QMessageBox, QLineEdit
import os
from core.pdf_utils import watermark_pdf

class WatermarkUI(QWidget):
    def __init__(self):
        super().__init__()
        self.current_pdf = None
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        lbl = QLabel("Watermark PDF")
        lbl.setObjectName("headerTitle")
        layout.addWidget(lbl)
        
        # File Loading
        top_layout = QHBoxLayout()
        self.btn_load = QPushButton("Load PDF")
        self.btn_load.clicked.connect(self._load_file)
        self.lbl_file = QLabel("No file loaded.")
        top_layout.addWidget(self.btn_load)
        top_layout.addWidget(self.lbl_file)
        top_layout.addStretch()
        layout.addLayout(top_layout)
        
        # Text Input
        self.txt_watermark = QLineEdit()
        self.txt_watermark.setPlaceholderText("CONFIDENTIAL")
        self.txt_watermark.setStyleSheet("padding: 5px; background: #2A2D2E; color: white; border: 1px solid #555;")
        layout.addWidget(QLabel("Watermark Text (Diagonal across all pages):"))
        layout.addWidget(self.txt_watermark)
        
        # Action Buttons
        self.btn_apply = QPushButton("Apply Watermark & Save")
        self.btn_apply.setStyleSheet("background-color: #007ACC;")
        self.btn_apply.clicked.connect(self._apply)
        layout.addWidget(self.btn_apply)
        layout.addStretch()

    def _load_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select PDF", "", "PDF Files (*.pdf)")
        if path:
            self.current_pdf = path
            self.lbl_file.setText(os.path.basename(path))

    def _apply(self):
        if not self.current_pdf: return QMessageBox.warning(self, "Warning", "Load a PDF first.")
        text = self.txt_watermark.text() or "CONFIDENTIAL"
        
        save_path, _ = QFileDialog.getSaveFileName(self, "Save PDF", "", "PDF Files (*.pdf)")
        if save_path:
            try:
                watermark_pdf(self.current_pdf, save_path, text)
                QMessageBox.information(self, "Success", "Watermark applied successfully!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed: {str(e)}")
