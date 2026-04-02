from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QFileDialog, QMessageBox
import os
from core.pdf_utils import extract_images

class ExtractUI(QWidget):
    def __init__(self):
        super().__init__()
        self.current_pdf = None
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        
        lbl = QLabel("Extract Images")
        lbl.setObjectName("headerTitle")
        layout.addWidget(lbl)

        layout.addWidget(QLabel("Load a PDF and extract all embedded images into an output folder."))
        
        # File Loading
        top_layout = QHBoxLayout()
        self.btn_load = QPushButton("Load PDF")
        self.btn_load.clicked.connect(self._load_file)
        self.lbl_file = QLabel("No file loaded.")
        top_layout.addWidget(self.btn_load)
        top_layout.addWidget(self.lbl_file)
        top_layout.addStretch()
        layout.addLayout(top_layout)
        
        # Action Button
        btn_layout = QHBoxLayout()
        self.btn_img = QPushButton("Extract Embedded Images")
        self.btn_img.setStyleSheet("background-color: #007ACC;")
        self.btn_img.clicked.connect(self._extract_images)
        btn_layout.addWidget(self.btn_img)
        btn_layout.addStretch()
        
        layout.addLayout(btn_layout)
        layout.addStretch()

    def _load_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select PDF", "", "PDF Files (*.pdf)")
        if path:
            self.current_pdf = path
            self.lbl_file.setText(os.path.basename(path))

    def _extract_images(self):
        if not self.current_pdf:
            return QMessageBox.warning(self, "Warning", "Load a PDF first.")
        
        dir_path = QFileDialog.getExistingDirectory(self, "Select Output Directory")
        if dir_path:
            try:
                count = extract_images(self.current_pdf, dir_path)
                QMessageBox.information(self, "Success", f"Extracted {count} images successfully!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed: {str(e)}")
