from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFileDialog, QMessageBox
import os
from core.pdf_utils import pdf_to_images

class Pdf2ImgUI(QWidget):
    def __init__(self):
        super().__init__()
        self.current_pdf = None
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        lbl = QLabel("PDF to Images")
        lbl.setObjectName("headerTitle")
        layout.addWidget(lbl)
        
        layout.addWidget(QLabel("Convert all pages of a PDF into high-quality PNG images."))
        
        # File Loading
        top_layout = QHBoxLayout()
        self.btn_load = QPushButton("Load PDF")
        self.btn_load.clicked.connect(self._load_file)
        self.lbl_file = QLabel("No file loaded.")
        top_layout.addWidget(self.btn_load)
        top_layout.addWidget(self.lbl_file)
        top_layout.addStretch()
        layout.addLayout(top_layout)
        
        # Action Buttons
        self.btn_export = QPushButton("Export Pages to Output Folder")
        self.btn_export.setStyleSheet("background-color: #007ACC;")
        self.btn_export.clicked.connect(self._export)
        
        layout.addWidget(self.btn_export)
        layout.addStretch()

    def _load_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select PDF", "", "PDF Files (*.pdf)")
        if path:
            self.current_pdf = path
            self.lbl_file.setText(os.path.basename(path))

    def _export(self):
        if not self.current_pdf:
            QMessageBox.warning(self, "Warning", "Please load a PDF file first.")
            return
            
        dir_path = QFileDialog.getExistingDirectory(self, "Select Output Directory")
        if dir_path:
            try:
                QMessageBox.information(self, "Processing", "Converting... this might take a moment.")
                pdf_to_images(self.current_pdf, dir_path)
                QMessageBox.information(self, "Success", "All pages exported successfully!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed: {str(e)}")
